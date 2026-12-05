# -*- coding: utf-8 -*-
"""Lote 13: renta PN - cedulas, depuracion y calculo (30 ejemplos)."""
from common import ex, uvt, pct, money, conv

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿Cuáles son los pasos del art. 336 para la cédula general?",
"""El artículo fija cinco pasos numerados. Este es el orden exacto:

**1.** Se **suman los ingresos** de todo concepto, **excepto dividendos y ganancias ocasionales**.

**2.** A esa suma se le restan los **ingresos no constitutivos de renta** imputables a cada ingreso.

**3.** Al valor resultante se le restan las **rentas exentas y deducciones especiales**, con dos límites: no más del **40%** del resultado del numeral 2, y **en todo caso** no más de **1.340 UVT anuales**.

**4.** En rentas **no laborales y de capital** se restan los **costos y gastos** procedentes e imputables a esas rentas.

**5.** Se puede deducir el **1% de las adquisiciones** con factura electrónica, sin exceder **240 UVT**, sin relación de causalidad y sin sujetarse al límite del numeral 3.

**Y un adicional del numeral 3:** 72 UVT por dependiente, hasta 4, **por encima** del límite.

**Ojo con el orden.** Los no constitutivos van antes que las exentas, y los costos del numeral 4 no compiten con el 40%. Cambiar el orden cambia el resultado.""",
"ET-336", 2026, art="ET arts. 336 y 336-1")

add("¿Los ingresos no constitutivos de renta tienen algún límite?",
"""**El art. 336 no les pone tope.** Es una diferencia importante frente a las rentas exentas.

El numeral 2 del art. 336 del ET dice: "a la suma anterior, se le restarán los **ingresos no constitutivos de renta** imputables a cada ingreso". **No menciona porcentaje ni cifra en UVT.**

El límite del **40% y las 1.340 UVT** aparece en el numeral 3, y aplica a "las **rentas exentas y las deducciones especiales**", no a los ingresos no constitutivos.

**Ejemplo.** Ingresos de $200.000.000, de los cuales $80.000.000 son no constitutivos:

1. Paso 1: $200.000.000
2. Paso 2: $200.000.000 − $80.000.000 = $120.000.000
3. El 40% se calcula sobre **$120.000.000**, no sobre $200.000.000
4. Tope: 40% de $120.000.000 = $48.000.000

**Por qué la distinción importa.** Un ingreso no constitutivo reduce la base **antes** del cálculo del 40%, así que también reduce el tope en pesos de las deducciones. No es neutro.

**Ojo:** los ingresos no constitutivos deben estar previstos **de manera taxativa** por la ley (art. 388).""",
"ET-336", 2026, art="ET arts. 336 y 388",
computos=[200000000, 80000000, 120000000, pct(120000000, 40)])

add("¿Qué diferencia hay entre un ingreso no constitutivo de renta y una renta exenta?",
"""Son figuras distintas, y el art. 336 del ET las trata en pasos separados.

**Ingreso no constitutivo de renta (numeral 2):** el ingreso **no forma parte** de la renta por su naturaleza. Se resta primero, sin límite.

**Renta exenta (numeral 3):** el ingreso **sí es renta**, pero la ley lo exonera. Se resta después, y queda sujeto al **40%** y a las **1.340 UVT**.

**Ejemplo comparativo.** Ingresos de $100.000.000:

| Caso | Tratamiento | Base |
|---|---|---|
| $30.000.000 no constitutivos | se restan en el numeral 2 | $70.000.000 |
| $30.000.000 rentas exentas | se restan en el numeral 3, con tope | $70.000.000 (si caben en el 40%) |

**Dónde se nota la diferencia.** Con ingresos altos, las rentas exentas se topan y las no constitutivas no:

1. Ingresos: $300.000.000
2. Tope del 40%: $120.000.000; tope en UVT: """ + conv(1340) + """
3. Si las rentas exentas suman $150.000.000, solo se restan $70.181.000
4. Si los no constitutivos suman $150.000.000, se restan **completos**

**Ojo:** ambos deben estar previstos de manera taxativa por la ley.""",
"ET-336", 2026, art="ET arts. 336 y 388",
computos=[100000000, 30000000, 70000000, 300000000,
          pct(300000000, 40), uvt(1340, 2026), 150000000])

add("¿Qué es exactamente el resultado del numeral anterior en el art. 336?",
"""Es el valor que queda **después de restar los ingresos no constitutivos**, no el ingreso bruto.

El numeral 3 del art. 336 del ET dice: las rentas exentas y deducciones especiales no pueden exceder el **40% del resultado del numeral anterior**. Y el numeral anterior (el 2) es el que resta los ingresos no constitutivos de renta.

**Ejemplo.** Ingresos de $150.000.000 y no constitutivos de $50.000.000:

1. Numeral 1: $150.000.000
2. Numeral 2: $150.000.000 − $50.000.000 = **$100.000.000** ← este es "el resultado del numeral anterior"
3. Numeral 3: tope = 40% de **$100.000.000** = **$40.000.000**

**El error frecuente** es calcular el 40% sobre el ingreso bruto: daría $60.000.000, un tope $20.000.000 más alto del que permite la norma.

**Y el segundo límite** sigue vigente: aunque el 40% dé $40.000.000, el tope absoluto de 1.340 UVT (""" + conv(1340) + """) puede ser menor. Se toma el menor de los dos.

**Ojo:** la deducción por dependientes y el 1% de compras van **por fuera** de este límite.""",
"ET-336", 2026, computos=[150000000, 50000000, 100000000,
                          pct(100000000, 40), pct(150000000, 40), uvt(1340, 2026)])

add("¿La deducción del 1% de compras exige pagar con tarjeta?",
"""**Sí, es uno de los cuatro requisitos.**

El numeral 5.3 del art. 336 del ET exige que la factura electrónica de venta **se encuentre pagada a través de tarjeta débito/crédito o cualquier medio electrónico** en el cual intervenga una **entidad vigilada por la Superintendencia Financiera**, o quien haga sus veces, **dentro del período gravable** en el cual se solicita la deducción.

**Los cuatro requisitos completos:**
1. que la adquisición **no** se haya pedido como costo, deducción, IVA descontable, ingreso no constitutivo, renta exenta, descuento tributario u otro beneficio (5.1);
2. **factura electrónica de venta con validación previa**, identificando al adquirente con nombres, apellidos y NIT (5.2);
3. **pago electrónico** con entidad vigilada, dentro del período de la deducción (5.3);
4. que la factura la haya expedido un **sujeto obligado** a expedirla (5.4).

**Ejemplo.** Compras de $50.000.000 pagadas en efectivo: **no califican** para la deducción del 1%, aunque tengan factura electrónica.

**Ojo:** el pago debe ocurrir **dentro del período gravable** en que se pide la deducción. Pagar la factura el año siguiente la saca del beneficio de ese año.""",
"ET-336", 2026, computos=[50000000])

add("Si uso una compra como costo, ¿puedo deducir también el 1%?",
"""**No.** El numeral 5.1 del art. 336 del ET lo prohíbe expresamente.

El requisito es que la adquisición **no haya sido solicitada como**:
- costo o deducción en el impuesto sobre la renta;
- impuesto descontable en IVA;
- ingreso no constitutivo de renta ni ganancia ocasional;
- renta exenta;
- descuento tributario;
- **u otro tipo de beneficio o crédito fiscal**.

**Qué evita.** El doble beneficio sobre la misma compra.

**Ejemplo.** Compra de mercancía por $100.000.000:

| Uso | ¿Aplica el 1%? |
|---|---|
| Se lleva como costo de la venta | **No** |
| Se lleva como IVA descontable | **No** |
| Gasto personal sin otro beneficio | **Sí**, 1% = $1.000.000, con tope de 240 UVT |

**Cómo se controla.** La DIAN puede cruzar la factura electrónica con las casillas de la declaración: si la misma factura aparece como costo y como base del 1%, salta la inconsistencia.

**Ojo:** el tope de la deducción es de 240 UVT anuales (""" + conv(240) + """), y no puede generar pérdidas.""",
"ET-336", 2026, computos=[100000000, pct(100000000, 1), uvt(240, 2026)])

add("¿La deducción del 1% puede generarme pérdida?",
"""**No.** El numeral 5 del art. 336 del ET lo dice al final: la deducción **no podrá dar lugar a pérdidas**.

**Qué significa.** Si la deducción del 1% supera la renta líquida, el exceso **no se convierte en pérdida** ni se arrastra. Simplemente se agota en cero.

**Ejemplo.** Renta líquida antes de la deducción: $500.000. Renta exenta del 25% ya aplicada. Deducción del 1% de compras: $1.000.000.

1. La deducción no puede llevar la base por debajo de cero
2. Se aplica solo hasta $500.000
3. Los $500.000 restantes **se pierden**

**Las otras dos características del mismo numeral:**
- **no está sujeta** al límite del 40%/1.340 UVT del numeral 3;
- **no se tiene en cuenta** para el cálculo de la retención en la fuente.

**Ojo:** es un beneficio acotado. Su atractivo está en que opera por fuera de los límites generales, no en que sea ilimitado.""",
"ET-336", 2026, computos=[500000, pct(1000000, 1), 1000000])

add("¿Los topes indicativos del art. 336-1 aplican solo a rentas de trabajo?",
"""El artículo los menciona **expresamente para rentas de trabajo**, con un 60%.

El art. 336-1 del ET: para efectos del art. 336, la DIAN podrá **estimar topes indicativos** de costos y gastos deducibles. Y precisa: "**para las rentas de trabajo** en las cuales procedan costos y gastos deducibles, estos se estiman en **sesenta por ciento (60%) de los ingresos brutos**".

**Qué significa "para las rentas de trabajo".** Aplica a las rentas de trabajo **sin relación laboral** (las del numeral 4 del art. 336), que son las que admiten costos y gastos. Un asalariado no tiene costos que estimar.

**Ejemplo.** Honorarios de $100.000.000 como independiente:

1. Tope indicativo: 60% = **$60.000.000**
2. Si sus gastos son $45.000.000, está dentro del tope y no informa nada especial
3. Si sus gastos son $75.000.000, excede el tope y debe **informarlo** en la declaración

**Y hay una salida del artículo:** la DIAN "podrá ampliar esta regla a otros documentos transmitidos de forma electrónica".

**Ojo:** es un tope **indicativo**, no un límite absoluto. Se puede exceder; lo que no se puede es ocultarlo.""",
"ET-336-1", 2026, art="ET arts. 336 y 336-1",
computos=[100000000, pct(100000000, 60), 45000000, 75000000])

add("¿Qué sanción hay si excedo el tope de gastos y no lo informo?",
"""La del **literal d) del numeral 1 del art. 651** del ET.

El art. 336-1 del ET: cuando el contribuyente exceda el tope indicativo de costos y gastos deducibles para cualquiera de las actividades económicas que realice, **deberá indicarlo expresamente en su declaración de renta, de manera informativa**. Y agrega: "el incumplimiento de la obligación informativa prevista en este artículo estará sometida a la sanción de que trata el **literal d) del numeral 1 del art. 651**".

**Qué implica.** No es una sanción por exceder el tope: es una sanción por **no informarlo**. Exceder es legítimo si hay soportes; callarlo no.

**Ejemplo.** Gastos de $80.000.000 sobre ingresos de $100.000.000 (tope indicativo $60.000.000):

1. Exceso: $20.000.000
2. Debe marcarse la casilla informativa
3. Si no se marca, aplica la sanción del art. 651

**Y los soportes:** factura electrónica de venta, comprobante de nómina electrónica o documentos equivalentes electrónicos, según el mismo artículo.

**Ojo:** el texto del art. 651 **no forma parte de la fuente consultada**, así que aquí se identifica la remisión, no el monto de la sanción.""",
"ET-336-1", 2026, art="ET arts. 336-1 y 651",
computos=[100000000, 80000000, pct(100000000, 60), 20000000])

add("¿Cómo se depura la cédula de pensiones?",
"""Con los mismos pasos básicos, pero con una excepción importante en el límite.

El art. 337 del ET: para establecer la renta líquida cedular, **del total de ingresos se restarán los ingresos no constitutivos de renta y las rentas exentas**, considerando los límites previstos en el Estatuto y **especialmente las rentas exentas del numeral 5 del art. 206**.

**Los pasos:**
1. Total de ingresos de la cédula (pensiones, indemnizaciones sustitutivas, devoluciones de saldos);
2. menos ingresos no constitutivos de renta;
3. menos rentas exentas, con los límites aplicables.

**La excepción clave.** El art. 388 del ET dice que la limitación del **40%** no aplica al pago de **pensiones**, indemnizaciones sustitutivas ni devoluciones de ahorro pensional. Es decir: en esta cédula no hay tope del 40%.

**Ejemplo.** Pensión de $80.000.000 mensuales en 2026, con exención de 1.000 UVT:

1. Ingreso anual: $960.000.000
2. Exención aplicable: 1.000 UVT × 12 = """ + conv(1000) + """ mensuales × 12
3. La parte gravada es el exceso mensual, acumulado en el año

**Ojo:** esta cédula es independiente de la general; no se mezclan sus límites.""",
"ET-337", 2026, art="ET arts. 206, 337 y 388",
computos=[80000000, 960000000, uvt(1000, 2026)])

add("Recibí $30.000.000 de dividendos y quiero restar $2.000.000 de gastos de administración. ¿Puedo?",
"""**No.** La cédula de dividendos **no admite costos ni deducciones**, y eso lo dice el art. 330 del ET de forma expresa.

**La lógica.** El dividendo sale de una utilidad que la sociedad ya calculó después de restar sus costos y gastos. Permitir otra deducción en cabeza del socio sería deducir dos veces la misma erogación.

**Ejemplo con sus cifras:**

1. Dividendo: $30.000.000
2. Gastos de administración: $2.000.000
3. Renta líquida de la cédula de dividendos: **$30.000.000**
4. Los $2.000.000 **no se restan** en esa cédula

**¿Y en la cédula general?** Tampoco. El art. 332 prohíbe imputar una misma deducción en más de una cédula, y el art. 330 impide el reconocimiento simultáneo en distintas cédulas.

**Ojo:** lo que sí existe es la **retención** del parágrafo del art. 242, que se imputa contra el impuesto (art. 373), pero eso no reduce la base.

Para su caso concreto, consulte a un contador.""",
"ET-330", 2026, art="ET arts. 330, 332, 342 y 373", computos=[30000000, 2000000])
add("¿Los dividendos de una sucesión ilíquida tributan igual que los de una persona natural?",
"""**Sí, con la misma regla**, siempre que el causante fuera residente.

El art. 342 del ET: son ingresos de la cédula de dividendos los recibidos por **socios, accionistas, comuneros, asociados, suscriptores y similares** que sean **personas naturales residentes** y **sucesiones ilíquidas de causantes que al momento de su muerte eran residentes**.

**La condición temporal es clave:** "que al momento de su muerte eran residentes". Si el causante no era residente, la sucesión no entra en esta regla.

**Y el art. 242** se refiere también a "sucesiones ilíquidas de causantes que al momento de su muerte eran residentes del país", con el mismo tratamiento de subcédulas.

**Ejemplo.** Sucesión ilíquida de un causante residente que recibe $60.000.000 de dividendos:

1. Entra a la cédula de dividendos
2. Se divide en subcédulas según el art. 343
3. No admite costos ni deducciones

**Ojo:** la sucesión ilíquida es un contribuyente distinto de los herederos. Los dividendos se gravan en cabeza de la sucesión mientras esté ilíquida, no directamente en la de cada heredero.""",
"ET-342", 2026, art="ET arts. 242, 330, 342 y 343", computos=[60000000])

add("Muéstreme un ejemplo con las dos subcédulas de dividendos.",
"""Con dos orígenes distintos, cada uno va a su subcédula.

El art. 343 del ET: se conforman **dos subcédulas**:
1. dividendos distribuidos según el **numeral 3 del art. 49** (no constitutivos de renta para la sociedad) → gravados a la tarifa del **inciso 1 del art. 242**;
2. dividendos provenientes de utilidades calculadas conforme al **parágrafo 2 del art. 49** (ya gravadas) → con el tratamiento que el artículo indica.

**Ejemplo.** Un socio recibe:
- $40.000.000 de utilidades no gravadas en cabeza de la sociedad;
- $25.000.000 de utilidades ya gravadas.

**Subcédula 1:** $40.000.000, a la tarifa del inciso 1 del art. 242 (que remite al art. 241).

**Subcédula 2:** $25.000.000, con el tratamiento del parágrafo 2 del art. 49. Y el art. 242 precisa que el impuesto del inciso anterior **se aplica una vez disminuido** el impuesto correspondiente.

**Lo que NO se hace:** sumar $65.000.000 y aplicar una sola tarifa.

**Ojo:** ninguna de las dos subcédulas admite costos ni deducciones (art. 330). Y el parágrafo del art. 242 fija además una tabla de **retención** con umbral de 1.090 UVT.""",
"ET-343", 2026, art="ET arts. 49, 242, 330 y 343",
computos=[40000000, 25000000, 65000000, 1090])

add("¿Qué son las rentas líquidas especiales que menciona el art. 331?",
"""Son rentas con un tratamiento de depuración propio, distinto de las cédulas.

El art. 331 del ET, después de ordenar la suma de las rentas líquidas cedulares, aclara: "Lo anterior, **sin perjuicio de las rentas líquidas especiales**".

**Qué significa.** Existen rentas que la ley calcula con reglas propias y que no se depuran por el esquema cedular ordinario. El artículo las menciona pero **no las enumera ni las regula**: remite a las normas que las crean.

**Ejemplo de la lógica.** Una renta líquida especial se determina con su propia fórmula legal y luego se incorpora al cálculo, sin pasar por los pasos del art. 336.

**Qué no puedo decirle.** El listado concreto de rentas líquidas especiales, porque esas normas **no forman parte de la fuente consultada**.

**Por qué la aclaración importa.** Si alguien le dice "toda renta se depura por cédulas", está omitiendo esta salvedad del propio art. 331.

**Ojo:** la existencia de esta cláusula es una advertencia de que el esquema del art. 330 no es el único camino.""",
"ET-331", 2026, art="ET arts. 330 y 331")

add("¿El art. 329 cambia algo frente al resto del Estatuto?",
"""No: **subordina** el cálculo de las personas naturales al resto de las reglas.

El art. 329 del ET tiene dos incisos:
1. el impuesto de las personas naturales residentes **se calculará y ajustará de conformidad con las reglas dispuestas en el presente título**;
2. "Las normas previstas en el presente Título se aplicarán **sin perjuicio de lo previsto en el Título I**".

**Qué significa el segundo inciso.** El Título de las personas naturales no deroga ni reemplaza las reglas generales del Título I (sujetos, hecho generador, base, deducciones generales). Las complementa.

**Ejemplo.** Una deducción que el Título I exige soportar con factura sigue exigiendo ese soporte, aunque el art. 336 no lo repita.

**Por qué importa.** Es la norma que evita leer el régimen cedular como un sistema cerrado. Las condiciones generales siguen aplicando.

**Ojo:** es un artículo de encuadre, no de cálculo. No fija bases ni tarifas.""",
"ET-329", 2026, art="ET arts. 329 y 336")

add("Cálculo completo: asalariado con $180.000.000, aportes de $9.000.000 y dos dependientes.",
"""Voy paso a paso con el art. 336, UVT de 2026 ($52.374).

**Paso 1 — ingresos.**
`$180.000.000` (solo rentas de trabajo, sin dividendos ni ganancias ocasionales).

**Paso 2 — ingresos no constitutivos.**
No hay: `$180.000.000`.

**Paso 3 — rentas exentas y deducciones, con dos límites.**
- Aportes obligatorios a salud y pensión: $9.000.000
- Renta exenta del 25% (numeral 10 del art. 206): 25% de $180.000.000 = $45.000.000, **topada** en 790 UVT = """ + conv(790) + """
- Subtotal de exentas y deducciones: $9.000.000 + $41.375.000 = **$50.375.000**
- Tope del 40% de $180.000.000: **$72.000.000**
- Tope en UVT: """ + conv(1340) + """
- Límite aplicable: **$70.181.000** (el menor)
- Como $50.375.000 no supera el límite, se resta completo: `$180.000.000 − $50.375.000 = $129.625.000`

**Adicional — dependientes.**
72 UVT × 2 = 144 UVT. """ + conv(144) + """ **por encima** del límite anterior.

`$129.625.000 − $7.542.000 = $122.083.000`

**Paso 4.** No hay costos ni gastos (renta laboral asalariada).

**Resultado:** renta líquida de la cédula general = **$122.083.000**. A esa base se aplica la tabla del art. 241.""",
"ET-336", 2026, art="ET arts. 206, 241 y 336",
computos=[180000000, 9000000, pct(180000000, 25), uvt(790, 2026),
          50375000, pct(180000000, 40), uvt(1340, 2026), 129625000,
          uvt(144, 2026), 7542000, 122083000, 144])

add("Cálculo: independiente con honorarios de $150.000.000 y gastos de $40.000.000.",
"""Con dos opciones, porque el art. 336 obliga a **elegir**.

**Opción A — restar gastos (numeral 4).**

1. Honorarios: $150.000.000
2. Gastos procedentes: −$40.000.000
3. Base: **$110.000.000**
4. Sobre esa base se aplican las demás deducciones y rentas exentas, con el 40% de $110.000.000 = $44.000.000 como tope

**Opción B — renta exenta del 25% (numeral 10 del art. 206).**

1. 25% de $150.000.000 = $37.500.000
2. Tope: 790 UVT = """ + conv(790) + """
3. Exención aplicable: **$37.500.000**
4. Base: $150.000.000 − $37.500.000 = **$112.500.000**

**Comparación de bases:** $110.000.000 (opción A) frente a $112.500.000 (opción B). **Conviene la opción A.**

**El punto de equilibrio.** La opción A gana mientras los gastos superen la exención efectiva del 25% (con tope). Aquí: $40.000.000 > $37.500.000.

**Advertencia.** No se pueden sumar las dos: el numeral 4 del art. 336 dice "**deberán optar**".

**Y recuerde:** en la opción B no se restan gastos, así que no hay soportes que aportar; en la opción A hay que probar cada gasto (art. 334).""",
"ET-336", 2026, art="ET arts. 206, 334 y 336",
computos=[150000000, 40000000, 110000000, pct(110000000, 40),
          pct(150000000, 25), uvt(790, 2026), 112500000])

add("Cálculo: asalariado con salario, arriendo y dividendos.",
"""Tres cédulas, tres depuraciones.

**Datos del año 2026:**
- salario: $120.000.000
- arriendo: $36.000.000, con gastos de $6.000.000
- dividendos: $20.000.000

**Cédula general (art. 336):**

1. Ingresos: $120.000.000 + $36.000.000 = $156.000.000
2. Sin ingresos no constitutivos: $156.000.000
3. Costos y gastos del arriendo (numeral 4): −$6.000.000 → $150.000.000
4. Rentas exentas y deducciones: el 25% del numeral 10 sobre los pagos laborales. 25% de $120.000.000 = $30.000.000, bajo el tope de 790 UVT (""" + conv(790) + """)
5. Tope del 40% de $150.000.000 = $60.000.000 → cabe
6. Renta líquida de la cédula general: $150.000.000 − $30.000.000 = **$120.000.000**

**Cédula de dividendos (art. 343):**

- $20.000.000, sin costos ni deducciones → **$20.000.000**

**Renta líquida gravable (art. 331):** $120.000.000 + $20.000.000 = **$140.000.000**

**Ojo con dos detalles:** el 25% se calcula solo sobre los pagos laborales, no sobre el arriendo; y los gastos del arriendo no compiten con el 40%.""",
"ET-336", 2026, art="ET arts. 330, 331, 336 y 343",
computos=[120000000, 36000000, 6000000, 20000000, 156000000, 150000000,
          pct(120000000, 25), uvt(790, 2026), pct(150000000, 40), 140000000])

add("Si no tengo soportes de un gasto, ¿puedo restarlo igual?",
"""**No.** El gasto sin soporte no es deducible, y hay una facultad específica de control.

El art. 336 del ET, numeral 4, exige que los costos y gastos "cumplan con los **requisitos generales** para su procedencia establecidos en las normas de este Estatuto".

**Y el art. 334:** para efectos del control de los costos y gastos, la DIAN adelantará **programas de fiscalización** para verificar el cumplimiento de esos criterios.

**Los soportes que pide el sistema (art. 336-1):**
- **factura electrónica de venta**;
- **comprobante de nómina electrónica**;
- **documentos equivalentes electrónicos**.

**Ejemplo.** Declarar $30.000.000 de gastos sin factura electrónica:

1. La DIAN los rechaza en una fiscalización
2. Se suman a la renta líquida
3. Aumenta el impuesto, más sanciones

**Ojo:** en la **opción B** del art. 336 (renta exenta del 25%) no hay gastos que soportar, porque no se restan. Es una de las razones por las que a veces conviene esa vía aunque la base sea algo mayor.

**Y el art. 336-1** agrega que, si se exceden los topes indicativos, hay que informarlo.""",
"ET-336", 2026, art="ET arts. 334, 336 y 336-1",
computos=[30000000])

add("¿Puedo aplicar la renta exenta del 25% si soy independiente y además tengo gastos?",
"""**Debe elegir una de las dos vías**, no acumularlas.

El art. 336 del ET, numeral 4: para las rentas de trabajo que no provengan de relación laboral, los contribuyentes "**deberán optar** entre restar los costos y gastos procedentes **o** la renta exenta prevista en el numeral 10 del art. 206".

**Ejemplo.** Honorarios de $90.000.000, gastos de $20.000.000:

| Opción | Cálculo | Base |
|---|---|---|
| A — gastos | $90.000.000 − $20.000.000 | **$70.000.000** |
| B — 25% | $90.000.000 − $22.500.000 | **$67.500.000** |

Aquí conviene la **opción B**, porque la exención ($22.500.000) supera los gastos ($20.000.000).

**Cómo decidir en general.** Compare los gastos comprobables con el 25% de los ingresos, recordando que la exención tiene tope de **790 UVT** (""" + conv(790) + """). Por encima de ese tope, la opción de gastos suele ganar.

**Ojo:** en la opción B no se declaran gastos, así que no hay riesgo de rechazo por falta de soporte. En la opción A, cada gasto debe probarse.""",
"ET-336", 2026, art="ET arts. 206 y 336",
computos=[90000000, 20000000, 70000000, pct(90000000, 25), 67500000, uvt(790, 2026)])

add("¿Los costos y gastos del numeral 4 compiten con el límite del 40%?",
"""**No: se restan antes y por fuera del límite.**

El art. 336 del ET pone los costos y gastos en el **numeral 4**, y el límite del 40% está en el **numeral 3**. Son pasos distintos.

**El orden del artículo:**
1. numeral 1: ingresos;
2. numeral 2: menos ingresos no constitutivos;
3. numeral 3: menos rentas exentas y deducciones, **con el límite del 40%/1.340 UVT**;
4. numeral 4: menos costos y gastos de rentas no laborales y de capital.

**Ejemplo.** Ingresos de $200.000.000, de los cuales $80.000.000 son de arriendo con $30.000.000 de gastos:

1. Ingresos: $200.000.000
2. Costos y gastos (numeral 4): −$30.000.000 → $170.000.000
3. Rentas exentas y deducciones (numeral 3): tope del 40% sobre $170.000.000 = **$68.000.000**

**Fíjese en el efecto.** Los gastos **reducen la base sobre la que se calcula el 40%**, así que indirectamente también reducen el tope de las exentas. No es que "no tengan efecto" sobre el límite: lo que no hacen es consumirlo.

**Ojo:** si el orden se invierte, el tope del 40% sale más alto y el resultado cambia.""",
"ET-336", 2026, computos=[200000000, 80000000, 30000000, 170000000, pct(170000000, 40)])

add("¿El 1% de compras cuenta para el límite del 40%?",
"""**No.** El numeral 5 del art. 336 del ET lo excluye expresamente.

Dice: "La deducción de que trata el presente numeral **no se encuentra sujeta al límite previsto en el numeral 3** del presente artículo y **no se tendrá en cuenta para el cálculo de la retención en la fuente**, ni podrá dar lugar a pérdidas."

**Es decir, tres exclusiones:**
1. no consume el 40%/1.340 UVT;
2. no afecta el cálculo de la retención;
3. no genera pérdidas.

**Ejemplo.** Ingresos de $200.000.000, rentas exentas que ya agotan el tope de """ + conv(1340) + """, y compras con factura electrónica por $50.000.000:

1. Deducción del 1%: $500.000
2. Se resta **además** de lo ya aplicado
3. Base final: (renta tras el tope) − $500.000

**Ojo:** el tope propio de esta deducción es de **240 UVT** al año (""" + conv(240) + """), y es independiente de los otros límites.

**Por qué existe.** Es un incentivo a la formalización: premia comprar con factura electrónica y pagar por medios electrónicos.""",
"ET-336", 2026, computos=[200000000, uvt(1340, 2026), 50000000,
                          pct(50000000, 1), uvt(240, 2026)])

add("¿Qué pasa si mi empleador no me expide el certificado de ingresos y retenciones?",
"""No puede acreditarlo con ese documento, pero el certificado es una obligación del retenedor.

El art. 378 del ET: los agentes de retención **deberán expedir anualmente** a los asalariados un **Certificado de Ingresos y Retenciones** del año gravable inmediatamente anterior, según el formato que prescriba la DIAN.

**Y el art. 374:** en la **liquidación oficial**, el impuesto retenido se acredita **con base en el certificado** expedido por el retenedor.

**Qué puede hacer mientras tanto:**
1. **reclamarlo por escrito** al empleador, dejando constancia;
2. conservar los **desprendibles de nómina** y los soportes de las retenciones practicadas;
3. si el empleador no lo expide, la DIAN puede requerirlo: es una obligación legal del agente.

**Ejemplo.** Asalariado no declarante (art. 594): si no tiene el certificado, no puede usar ese documento como sustituto de la declaración.

**Ojo:** el certificado debe contener los datos del art. 379 (año gravable, ciudad, datos del asalariado y del retenedor, valores pagados y retenidos). Uno incompleto debilita la acreditación.""",
"ET-378", 2026, art="ET arts. 374, 378, 379 y 594")

add("¿Puedo presentar declaración de renta si no estoy obligado?",
"""**Puede presentarla, pero no produce efecto legal.**

El art. 594-2 del ET: "Las declaraciones tributarias presentadas por los **no obligados a declarar** no producirán **efecto legal alguno**".

**Qué significa.** No genera obligaciones ni derechos: no sirve para acreditar situación tributaria, no habilita devoluciones y no interrumpe términos.

**Ejemplo.** Persona con ingresos de $60.000.000, no responsable de IVA y patrimonio de $100.000.000, que cumple los topes del art. 592: si presenta declaración, esa declaración **no tiene efecto**.

**Por qué existe la regla.** Evita que se creen "declaraciones voluntarias" que luego se usen como base para solicitudes o para interrumpir términos.

**Qué hacer en su lugar.** Si cumple los requisitos de no obligado (arts. 592, 593 y 594-3), **no declara**. Si quiere acreditar su situación, el camino es el certificado de ingresos y retenciones (art. 594) cuando aplica.

**Ojo:** la regla es distinta de "declarar tarde" o "declarar mal", que sí producen efectos y sanciones.""",
"ET-594-2", 2026, art="ET arts. 592, 593, 594 y 594-2", computos=[592])

add("¿Los topes del art. 594-3 se suman o se aplican por separado?",
"""**Por separado: basta superar uno para quedar obligado.**

El art. 594-3 del ET: sin perjuicio del art. 592, para no estar obligado a declarar se tendrán en cuenta estos requisitos:

a) que los **consumos mediante tarjeta de crédito** no excedan **1.400 UVT**;
b) que el **total de compras y consumos** no supere **1.400 UVT**;
c) que el **valor total acumulado de consignaciones bancarias, depósitos o inversiones financieras** no exceda **1.400 UVT**.

**Cada uno tiene su propio tope de 1.400 UVT**, que en 2026 equivale a """ + conv(1400) + """

**Ejemplo.** Persona que cumple los topes de ingresos y patrimonio del art. 592, pero:

| Concepto | Valor | Tope 2026 | ¿Cumple? |
|---|---|---|---|
| Tarjeta de crédito | $50.000.000 | $73.324.000 | Sí |
| Compras y consumos | $80.000.000 | $73.324.000 | **No** |
| Consignaciones | $40.000.000 | $73.324.000 | Sí |

Con un solo "No", **queda obligada a declarar**.

**Ojo:** los tres topes son independientes; no se suman entre sí.""",
"ET-594-3", 2026, art="ET arts. 592 y 594-3",
computos=[uvt(1400, 2026), 50000000, 80000000, 40000000])

add("Soy asalariado con ingresos de $90.000.000. ¿Me obliga eso a declarar?",
"""**Depende del art. 592, no solo del art. 593.**

El art. 593 del ET exime a los asalariados cuyos ingresos provengan **al menos en 80%** de la relación laboral, con **patrimonio hasta 4.500 UVT** y sin ser responsables de IVA.

**Pero el art. 592, numeral 1, sigue aplicando:** no declaran las personas naturales que no sean responsables de IVA y que tengan **ingresos brutos inferiores a 1.400 UVT** y patrimonio **hasta 4.500 UVT**.

**Los topes en 2026:**
- 1.400 UVT = """ + conv(1400) + """
- 4.500 UVT = """ + conv(4500) + """

**Con ingresos de $90.000.000:**

1. Supera el tope de $73.324.000 del art. 592
2. El art. 593 no fija un tope propio de ingresos: exige el 80% laboral y el patrimonio
3. Hay que revisar si el art. 593 permite prescindir del tope de ingresos del art. 592

**Aquí está el punto fino.** El art. 593 dice "sin perjuicio de lo dispuesto en el numeral 1 del artículo anterior", lo que sugiere que **no lo deroga**: agrega requisitos, no los elimina.

**Recomendación:** con ingresos por encima de 1.400 UVT, verifique el caso con un contador antes de no declarar.""",
"ET-593", 2026, art="ET arts. 592 y 593",
computos=[90000000, uvt(1400, 2026), uvt(4500, 2026)])

add("¿La venta de mi casa cuenta para el tope de ingresos de no obligado a declarar?",
"""**El art. 593 la excluye de un cómputo, pero el art. 592 no hace esa exclusión.**

**El art. 593, parágrafo 2:** dentro de los ingresos que sirven de base para el cómputo del inciso 1 y del numeral 3 de ese artículo, **no deben incluirse** los correspondientes a la **enajenación de activos fijos**, ni los de **loterías, rifas, apuestas o similares**.

**El art. 592, numeral 1:** habla de "ingresos brutos inferiores a 1.400 UVT", **sin** esa exclusión expresa.

**Ejemplo.** Asalariado con salario de $60.000.000 que además vende un apartamento por $150.000.000:

| Prueba | Cómputo | Resultado |
|---|---|---|
| Art. 593 (80% laboral) | excluye la venta del activo fijo | cumple con el salario |
| Art. 592 (1.400 UVT) | suma ingresos brutos sin exclusión expresa | $210.000.000 > $73.324.000 |

**La lectura prudente:** la venta del activo fijo puede hacerlo superar el tope del art. 592, aunque no cuente para el 80% del art. 593.

**Ojo:** el parágrafo 3 del art. 593 sí incorpora las **pensiones** dentro de los ingresos de la relación laboral, lo que también hay que tener presente.""",
"ET-593", 2026, art="ET arts. 592 y 593",
computos=[60000000, 150000000, uvt(1400, 2026), 210000000])

add("¿La pensión cuenta como ingreso laboral para el 80% del art. 593?",
"""**Sí.** El parágrafo 3 del art. 593 del ET lo dice: para los efectos de ese artículo, dentro de los ingresos originados en la relación laboral o legal y reglamentaria **se entienden incorporadas las pensiones** de jubilación, vejez, invalidez y muerte.

**Qué implica.** Un pensionado puede cumplir el requisito del **80%** con su pensión, igual que un asalariado con su salario.

**Ejemplo.** Persona con:
- pensión: $48.000.000
- otros ingresos (arriendos): $10.000.000
- total: $58.000.000

1. Proporción "laboral" (pensión): 48/58 = **82,8%**
2. Cumple el 80%
3. Si además el patrimonio no supera 4.500 UVT (""" + conv(4500) + """) y no es responsable de IVA, no declara

**Ojo:** el parágrafo 2 excluye del cómputo los ingresos por **enajenación de activos fijos** y los de **loterías, rifas y apuestas**. Es decir, la pensión suma y esos otros no.

**Y recuerde** que la pensión tiene además su propia exención de 1.000 UVT mensuales (art. 206, numeral 5).""",
"ET-593", 2026, art="ET arts. 206 y 593",
computos=[48000000, 10000000, 58000000, uvt(4500, 2026)])

add("¿Qué pasa si mi patrimonio supera 4.500 UVT pero mis ingresos son bajos?",
"""**Queda obligado a declarar.** Los topes son acumulativos, no alternativos.

El art. 592 del ET, numeral 1, exige **tres condiciones a la vez** para no declarar:
1. no ser responsable de IVA;
2. ingresos brutos **inferiores a 1.400 UVT**;
3. patrimonio bruto al último día del año **que no exceda 4.500 UVT**.

**Si falla una, se pierde la exención de declarar.**

**Ejemplo.** Ingresos de $40.000.000 y patrimonio de $300.000.000:

1. Ingresos: por debajo de $73.324.000 ✓
2. Patrimonio: $300.000.000 > """ + conv(4500) + """ ✗
3. **Debe declarar**, aunque no le resulte impuesto

**Y ojo con el efecto combinado.** Si declara, entra al cálculo cedular completo: puede terminar pagando impuesto sobre rentas que, miradas solas, parecían pequeñas.

**El art. 593** repite el mismo tope de 4.500 UVT para asalariados, así que la conclusión no cambia por esa vía.

**Ojo:** el patrimonio se mide **bruto**, al **último día** del año gravable, no como promedio.""",
"ET-592", 2026, art="ET arts. 592 y 593",
computos=[40000000, 300000000, uvt(4500, 2026), uvt(1400, 2026)])
