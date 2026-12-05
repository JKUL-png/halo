# -*- coding: utf-8 -*-
"""Lote 7: renta de personas naturales - cedulas y rentas exentas (28 ejemplos)."""
from common import ex, uvt, pct, money, conv, ret_dividendos

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("¿Cómo se calcula el impuesto de renta de una persona natural en Colombia?",
"""Se calcula **por cédulas**, y cada una se depura por separado.

El art. 329 del ET: el impuesto sobre la renta y complementarios de las **personas naturales residentes** en el país se calcula y ajusta conforme a las reglas de ese título.

El art. 330 fija el método: la depuración de las rentas de cada cédula se efectúa **de manera independiente**, siguiendo las reglas del art. 26 aplicables a cada caso, y **el resultado constituye la renta líquida cedular**.

**Las tres cédulas del art. 330:**
a) **rentas de trabajo, de capital y no laborales**;
b) **rentas de pensiones**;
c) **dividendos y participaciones**.

**Dos reglas que evitan abusos:**
1. los ingresos no constitutivos de renta, costos, gastos, deducciones, rentas exentas y beneficios **no pueden reconocerse simultáneamente en distintas cédulas ni generar doble beneficio**;
2. las **pérdidas** de una cédula solo se compensan contra rentas **de la misma cédula**, en los períodos siguientes, con los límites vigentes.

**Y el art. 331:** se suman las rentas líquidas cedulares y a esa renta líquida gravable se aplica la tarifa del art. 241.""",
"ET-329", 2026, art="ET arts. 26, 329, 330 y 331")

add("¿Cuáles son las tres cédulas de las personas naturales?",
"""Las del art. 330 del ET:

**a) Rentas de trabajo, de capital y no laborales.** Esta es la llamada **cédula general**.
**b) Rentas de pensiones.**
**c) Dividendos y participaciones.**

**Qué entra en cada una** (art. 335 para la cédula general):
1. **rentas de trabajo**: las del art. 103 del ET;
2. **rentas de capital**: intereses, rendimientos financieros, arrendamientos, regalías y explotación de la propiedad intelectual;
3. **rentas no laborales**: todas las que no se clasifiquen en otra cédula, **excepto** dividendos y ganancias ocasionales.

**Dos precisiones del art. 330:**
- la cédula de **dividendos y participaciones no admite costos ni deducciones**;
- las pérdidas de una cédula **solo se compensan contra rentas de la misma cédula** en los períodos siguientes.

**Por qué la clasificación importa.** Cada cédula tiene sus propias deducciones, rentas exentas y límites. Un gasto mal ubicado se rechaza, y un beneficio no se puede usar dos veces.""",
"ET-330", 2026, art="ET arts. 330 y 335")

add("¿Qué ingresos son de la cédula general?",
"""El art. 335 del ET enumera tres grupos:

1. **Rentas de trabajo**: las señaladas en el **art. 103** del ET.
2. **Rentas de capital**: las obtenidas por **intereses, rendimientos financieros, arrendamientos, regalías y explotación de la propiedad intelectual**.
3. **Rentas no laborales**: **todos** los ingresos que **no se clasifiquen expresamente en ninguna otra cédula**, con excepción de los **dividendos y las ganancias ocasionales**.

**La lógica del numeral 3.** Es una bolsa residual: lo que no cabe en trabajo, capital, pensiones ni dividendos, cae en no laborales. Por eso es tan amplia.

**Ejemplo.** Un ingeniero recibe:
- salario → renta de trabajo;
- arriendo de un local → renta de capital;
- honorarios por consultoría independiente → renta de trabajo (art. 103) o no laboral, según el caso;
- venta de una máquina usada en su negocio → posiblemente renta no laboral.

**Ojo:** la clasificación define qué costos y gastos puede restar (art. 336, numeral 4).""",
"ET-335", 2026, art="ET arts. 103 y 335")

add("¿Qué ingresos forman la cédula de pensiones?",
"""El art. 337 del ET: son ingresos de esta cédula las **pensiones de jubilación, invalidez, vejez, de sobrevivientes y sobre riesgos laborales**, así como las provenientes de **indemnizaciones sustitutivas de las pensiones** o las **devoluciones de saldos de ahorro pensional**.

**Cómo se depura.** Para establecer la renta líquida cedular, del total de ingresos se restan los **ingresos no constitutivos de renta** y las **rentas exentas**, considerando los límites del Estatuto y **especialmente las rentas exentas del numeral 5 del art. 206**.

**Qué dice ese numeral 5.** Las pensiones están gravadas **solo en la parte del pago mensual que exceda de 1.000 UVT** a partir del 1 de enero de 1998, y el mismo tratamiento tienen las indemnizaciones sustitutivas y las devoluciones de saldos de ahorro pensional, con la fórmula que allí se indica.

**Ejemplo.** Pensión mensual de $60.000.000 en 2026: la parte que exceda 1.000 UVT (calculadas al momento de recibir el pago) es la gravada.

**Ojo:** esta cédula es independiente de la general; no se mezclan.""",
"ET-337", 2026, art="ET arts. 206 y 337")

add("¿Qué son los ingresos de la cédula de dividendos?",
"""El art. 342 del ET: son ingresos de esa cédula los recibidos por concepto de **dividendos y participaciones**, y **constituyen renta gravable** en cabeza de los **socios, accionistas, comuneros, asociados, suscriptores y similares** que sean **personas naturales residentes** y **sucesiones ilíquidas de causantes que al momento de su muerte eran residentes**.

**De dónde pueden venir:** de distribuciones de **sociedades y entidades nacionales** y de **sociedades y entidades extranjeras**.

**Recordatorio del art. 330:** la cédula de dividendos **no admite costos ni deducciones**. No hay manera de restarle gastos.

**Y el art. 343** la divide en **dos subcédulas**:
1. dividendos distribuidos según el **numeral 3 del art. 49** (no constitutivos de renta), gravados a la tarifa del **inciso 1 del art. 242**;
2. dividendos provenientes de utilidades calculadas conforme al **parágrafo 2 del art. 49** (gravadas), con el tratamiento que el artículo indica.

**Consecuencia.** Dos dividendos del mismo monto pueden tributar distinto según su origen.""",
"ET-342", 2026, art="ET arts. 330, 342 y 343")

add("¿Cómo se dividen los dividendos para efectos de renta?",
"""En **dos subcédulas**, según el art. 343 del ET:

1. **Primera subcédula:** dividendos y participaciones distribuidos según el cálculo del **numeral 3 del art. 49** del ET. La renta líquida de esta subcédula está gravada a la tarifa del **inciso 1 del art. 242**.
2. **Segunda subcédula:** dividendos y participaciones provenientes de utilidades calculadas conforme al **parágrafo 2 del art. 49**. El artículo remite al tratamiento que allí se indica.

**Qué distingue a las dos.** El origen de la utilidad: si al momento de distribuirse no constituía renta ni ganancia ocasional para la sociedad (numeral 3 del art. 49), va a la primera; si provenía de utilidades ya gravadas (parágrafo 2 del art. 49), va a la segunda.

**Y el art. 242** completa el cuadro: los dividendos de la primera subcédula se someten a la tarifa del **art. 241**; los de la segunda, a la tarifa del **art. 240**, aplicada **una vez disminuido el impuesto** del inciso anterior.

**Ojo:** esta separación existe porque gravar dos veces la misma utilidad sería confiscatorio; el sistema la ordena por subcédulas.""",
"ET-343", 2026, art="ET arts. 49, 242 y 343")

add("¿Cuánto puedo deducir por dependientes en 2026?",
f"""**72 UVT por dependiente, hasta 4 dependientes.**

El art. 336 del ET, numeral 3, después de fijar el límite del 40% y el tope de 1.340 UVT, agrega: sin perjuicio de lo establecido en el inciso 2 del art. 387, el trabajador podrá deducir, **en adición al límite anterior**, **setenta y dos (72) UVT por dependiente hasta un máximo de cuatro (4) dependientes**.

**Conversión con la UVT de 2026.** Con la UVT de $52.374:

1. Por dependiente: 72 × $52.374 = ${money(uvt(72, 2026).raw)} → aproximado **${uvt(72, 2026).s}**
2. Con 4 dependientes: 288 UVT
3. 288 × $52.374 = ${money(uvt(288, 2026).raw)} → aproximado **${uvt(288, 2026).s}**

**Detalle clave:** es **adicional** al límite del 40%/1.340 UVT, no compite con él. Y el tope de 4 dependientes es un número de personas, no un valor en UVT.

**Ojo:** "dependiente" se define en el art. 387 del ET, que también regula otras deducciones. No basta con sostener económicamente a alguien: hay que cumplir la definición.""",
"ET-336", 2026, computos=[uvt(72, 2026), uvt(288, 2026), 288])

add("¿Qué es la deducción del 1% de compras con factura electrónica?",
f"""Una deducción del **1% del valor de las adquisiciones**, con tope de **240 UVT** al año, en las condiciones del art. 336, numeral 5.

Ese numeral permite a las personas naturales que declaren ingresos de la cédula general solicitar como deducción, **independientemente de que tenga o no relación de causalidad** con la actividad productora de renta, el **uno por ciento (1%) del valor de las adquisiciones**, **sin que exceda doscientas cuarenta (240) UVT** en el año gravable.

**Requisitos (5.1 a 5.4):**
1. que la adquisición **no** se haya pedido como costo o deducción en renta, IVA descontable, ingreso no constitutivo, renta exenta, descuento tributario u otro beneficio;
2. que esté soportada con **factura electrónica de venta con validación previa**, identificando al adquirente con nombres, apellidos y NIT o documento;
3. que la factura esté **pagada** con tarjeta débito/crédito o medio electrónico con entidad vigilada por la Superintendencia Financiera, **dentro del período** en que se pide la deducción;
4. que la factura la haya expedido un **sujeto obligado** a expedirla.

**Tope en pesos de 2026:** 240 × $52.374 = ${money(uvt(240, 2026).raw)} → **${uvt(240, 2026).s}**.

**Ventaja:** no está sujeta al límite del 40%/1.340 UVT ni cuenta para la retención, y no puede generar pérdidas.""",
"ET-336", 2026, computos=[uvt(240, 2026)])

add("¿Cuál es el límite de rentas exentas y deducciones de la cédula general?",
f"""Dos límites que operan **al mismo tiempo**, y se toma el menor.

El art. 336 del ET, numeral 3: podrán restarse todas las rentas exentas y deducciones especiales imputables a la cédula general, **siempre que no excedan el 40%** del resultado de restar los ingresos no constitutivos de renta, **y que en todo caso no excedan 1.340 UVT anuales**.

**Ejemplo con ingresos de $150.000.000 y sin ingresos no constitutivos:**

1. 40% de $150.000.000 = $60.000.000
2. {conv(1340)}
3. Se toma el menor: **$60.000.000**
4. Renta líquida gravable: $150.000.000 − $60.000.000 = **$90.000.000**

**Y con ingresos de $300.000.000:**

1. 40% = $120.000.000
2. Tope en UVT: **${uvt(1340, 2026).s}**
3. Se toma el menor: **${uvt(1340, 2026).s}**

**Fíjese en que el tope en UVT solo muerde cuando el 40% supera ese valor**, es decir, con ingresos altos. Y la deducción por dependientes (72 UVT cada uno) es adicional.""",
"ET-336", 2026, computos=[pct(150000000, 40), uvt(1340, 2026), pct(300000000, 40), 1340])

add("¿Puedo restar costos y gastos en la cédula general?",
"""Sí, pero **solo en ciertas rentas**.

El art. 336 del ET, numeral 4: en la depuración de las **rentas no laborales y las rentas de capital** se pueden restar los costos y gastos que cumplan los requisitos generales de procedencia y que sean **imputables a esas rentas específicas**.

Y agrega: en esos mismos términos se pueden restar los costos y gastos asociados a **rentas de trabajo que no provengan de una relación laboral o legal y reglamentaria**, caso en el cual los contribuyentes deben **optar** entre restar los costos y gastos procedentes **o** la renta exenta del **numeral 10 del art. 206**, conforme al parágrafo 5 de ese artículo.

**La palabra clave es "optar".** No se pueden tomar las dos cosas por el mismo ingreso.

**Ejemplo.** Un consultor independiente con ingresos de $100.000.000 y gastos de $30.000.000:

- **Opción A:** restar los $30.000.000 de gastos;
- **Opción B:** aplicar la renta exenta del 25% del numeral 10 del art. 206.

Debe calcular cuál le conviene, pero no sumar ambas.

**Ojo:** en rentas de trabajo **asalariadas** no se restan costos y gastos: solo deducciones y rentas exentas.""",
"ET-336", 2026, art="ET arts. 206 y 336", computos=[30000000, 100000000])

add("¿Qué son los topes indicativos de costos y gastos de la DIAN?",
"""Son **referencias** que la DIAN puede fijar para estimar costos y gastos deducibles.

El art. 336-1 del ET: para efectos del art. 336, la DIAN podrá **estimar topes indicativos** de costos y gastos deducibles. Y precisa: para las **rentas de trabajo** en las cuales procedan costos y gastos deducibles, estos se estiman en el **sesenta por ciento (60%) de los ingresos brutos**.

**Si el contribuyente excede el tope**, debe **indicarlo expresamente en su declaración de renta, de manera informativa**, y la DIAN incluirá la casilla correspondiente en el formulario.

**Soporte:** esos costos y gastos deben estar soportados con **factura electrónica de venta**, **comprobante de nómina electrónica** o **documentos equivalentes electrónicos**, y ser deducibles si cumplen los requisitos legales.

**Sanción por no informar:** el incumplimiento de esa obligación informativa está sometido a la sanción del **literal d) del numeral 1 del art. 651** del ET.

**Ejemplo.** Rentas de trabajo sin relación laboral por $100.000.000: el tope indicativo sería $60.000.000. Si sus gastos son $75.000.000, debe informarlo expresamente.""",
"ET-336-1", 2026, art="ET arts. 336, 336-1 y 651", computos=[pct(100000000, 60), 75000000])

add("¿Cómo se suman las cédulas para llegar a la renta líquida gravable?",
"""El art. 331 del ET: para determinar la **renta líquida gravable** a la que se aplican las tarifas del art. 241, se **suman las rentas líquidas cedulares** obtenidas en:

- rentas de **trabajo**;
- rentas de **capital**;
- rentas **no laborales**;
- rentas de **pensiones**;
- **dividendos y participaciones**.

Y a esa renta líquida gravable se aplica la tarifa del **art. 241**.

**Dos precisiones del artículo:**
1. lo anterior es **sin perjuicio de las rentas líquidas especiales**;
2. las pérdidas de las rentas... (el artículo continúa con la regla de compensación de pérdidas).

**Cómo se ve en la práctica:**
1. renta líquida de la cédula general: $80.000.000
2. renta líquida de pensiones: $20.000.000
3. renta líquida de dividendos: $10.000.000
4. **Renta líquida gravable: $110.000.000**
5. Se aplica la tabla del art. 241

**Ojo:** la tabla del art. 241 es una **imagen** en la fuente consultada, así que aquí se explica la mecánica, no los rangos.""",
"ET-331", 2026, art="ET arts. 241 y 331", computos=[80000000 + 20000000 + 10000000])

add("¿Puedo restar una renta exenta en una cédula donde no tengo ingresos?",
"""**No.** El art. 332 del ET: **solo podrán restarse beneficios tributarios en las cédulas en las que se tengan ingresos**. Y **no se podrá imputar en más de una cédula una misma renta exenta o deducción**.

**Qué evita.** Que un contribuyente use una renta exenta para generar o aumentar un saldo a favor en una cédula sin ingresos, o que la duplique.

**Ejemplo.** Si solo tiene rentas de trabajo, no puede aplicar la renta exenta de pensiones para reducir su base: esa cédula no tiene ingresos.

**Y el art. 330 refuerza:** los conceptos susceptibles de restarse no pueden reconocerse simultáneamente en distintas cédulas **ni generar doble beneficio**.

**Consecuencia práctica.** Al organizar la declaración, primero se identifican los ingresos por cédula; después se asignan los beneficios a la cédula que los admite y que tiene ingresos. Nunca al revés.""",
"ET-332", 2026, art="ET arts. 330 y 332")

add("¿Para qué sirve la renta presuntiva en la declaración de personas naturales?",
"""El art. 333 del ET: para efectos de los **arts. 188 y siguientes**, la **base de renta presuntiva** del contribuyente **se comparará con la renta de la cédula general**.

**Qué significa.** La renta presuntiva es un mínimo de renta que la ley presume por la sola tenencia de patrimonio. En personas naturales, esa comparación se hace contra la **renta de la cédula general**, no contra el total de las cédulas.

**Por qué importa la precisión.** Si se comparara contra el total, las rentas de pensiones o de dividendos podrían "cubrir" la presuntiva y diluir su efecto. El artículo limita la comparación a la cédula general.

**Ejemplo.** Cédula general con renta líquida de $40.000.000 y renta presuntiva de $55.000.000: la base a considerar sería la presuntiva, en los términos de los arts. 188 y siguientes.

**Ojo:** este artículo es una norma de remisión; el cálculo de la presuntiva está en los arts. 188 y siguientes, que no forman parte de la fuente consultada.""",
"ET-333", 2026, art="ET arts. 188 y 333")

add("¿La DIAN puede revisar mis costos y gastos?",
"""**Sí.** El art. 334 del ET: para efectos del control de los costos y gastos, la DIAN adelantará **programas de fiscalización** para verificar el cumplimiento de los criterios establecidos en el Estatuto para su aceptación.

**Qué implica.** La deducción de costos y gastos no es automática: debe cumplir los requisitos generales y soportarse. La Administración tiene una facultad específica de verificación sobre este punto.

**Se conecta con:**
- art. 336, numeral 4: los costos y gastos deben cumplir los requisitos generales de procedencia;
- art. 336-1: soporte con factura electrónica, nómina electrónica o documentos equivalentes, y obligación de informar si se exceden los topes indicativos;

**Ejemplo.** Si declara $80.000.000 de gastos sin soportes electrónicos, ese es exactamente el punto que un programa de fiscalización revisaría.

**Recomendación.** Conservar los soportes es parte de la deducción, no un requisito posterior.""",
"ET-334", 2026, art="ET arts. 334 y 336-1")

add("¿Hasta cuánto está exenta la pensión en renta?",
"""Hasta **1.000 UVT del pago mensual**.

El numeral 5 del art. 206 del ET: las **pensiones de jubilación, invalidez, vejez, de sobrevivientes y sobre riesgos profesionales** estuvieron exentas hasta el año gravable de 1997; **a partir del 1 de enero de 1998 están gravadas solo en la parte del pago mensual que exceda de 1.000 UVT**.

**El mismo tratamiento** tienen las **indemnizaciones sustitutivas de las pensiones** y las **devoluciones de saldos de ahorro pensional**. Para ese efecto, el valor exonerado es el que resulte de multiplicar la suma equivalente a **1.000 UVT**, calculadas **al momento de recibir la indemnización**, por el **número de meses** a los cuales esta corresponda.

**Cuánto son 1.000 UVT en 2026.** Con la UVT de $52.374:

1. 1.000 × $52.374 = **$52.374.000**
2. Art. 868: ya es múltiplo de mil

**Ejemplo.** Pensión mensual de $40.000.000 en 2026: está por debajo de $52.374.000, así que no hay parte gravada por este concepto.

**Ojo:** la UVT se toma del año del pago, no de un año fijo.""",
"ET-206", 2026, computos=[uvt(1000, 2026)])

add("¿Cuánto es la renta exenta del 25% y cuál es su límite?",
f"""El **25% de los pagos laborales**, con un límite de **790 UVT anuales**.

El numeral 10 del art. 206 del ET: está exento el **veinticinco por ciento (25%) del valor total de los pagos laborales**, **limitada anualmente a setecientos noventa (790) UVT**.

**Cómo se calcula, en el orden del artículo:** la renta exenta se efectúa **una vez se detraiga** del valor total de los pagos laborales recibidos:
1. los **ingresos no constitutivos de renta**;
2. las **deducciones**;
3. y las **demás rentas exentas diferentes** a la de ese numeral.

**Es decir, es lo último que se resta**, no lo primero. Ese orden cambia el resultado.

**Ejemplo.** Pagos laborales de $120.000.000, ingresos no constitutivos y deducciones por $20.000.000:

1. Base para el 25%: $120.000.000 − $20.000.000 = $100.000.000
2. 25% de $100.000.000 = $25.000.000
3. Tope: {conv(790)}
4. Se toma el menor: **$25.000.000**

**Ojo:** esta renta exenta compite con las demás dentro del límite del 40%/1.340 UVT del art. 336.""",
"ET-206", 2026, art="ET arts. 206 y 336", computos=[pct(100000000, 25), uvt(790, 2026), 1340])

add("¿Qué otras rentas de trabajo están exentas?",
"""El art. 206 del ET enumera varias. Las principales:

1. **Indemnizaciones por accidente de trabajo o enfermedad.**
2. **Indemnizaciones que impliquen protección a la maternidad.**
3. **Gastos de entierro del trabajador.**
4. **Auxilio de cesantía e intereses sobre cesantías**, con la condición y la tabla de 350 UVT que explica el propio numeral.
5. **Pensiones**, gravadas solo en la parte que exceda 1.000 UVT del pago mensual.
6. **Seguro por muerte, compensaciones por muerte y prestaciones sociales** de miembros de las Fuerzas Militares y de la Policía Nacional.
7. **Gastos de representación** de Magistrados de Tribunales, sus Fiscales y Procuradores Judiciales (50% del salario) y de Jueces de la República (25%).
8. **Exceso del salario básico** de Oficiales, Suboficiales y Soldados Profesionales de las Fuerzas Militares y de la Policía Nacional.
9. **Gastos de representación de rectores y profesores de universidades públicas**, que no pueden exceder del 50% de su salario.
10. **El 25% de los pagos laborales**, limitado a 790 UVT anuales.

**Y el parágrafo 1** delimita el alcance de las exenciones de los numerales 1, 2 y 3.

**Ojo:** son exenciones **taxativas**: no se extienden por analogía a situaciones parecidas.""",
"ET-206", 2026)

add("¿La prima de servicios está exenta de renta?",
"""**No por una exención propia.** El art. 206 del ET no incluye la prima de servicios entre las rentas exentas.

Lo que sí hace el art. 385 del ET es **excluirla del procedimiento 1 de retención**: ese procedimiento aplica a los pagos gravables **diferentes de la cesantía, los intereses sobre cesantía y la prima mínima legal de servicios del sector privado o de navidad del sector público**.

**Es decir:** la prima queda por fuera de ese cálculo de retención, pero eso **no la vuelve exenta** de renta.

**Cómo se refleja.** En la declaración de renta, la prima es un pago laboral más, y entra en la base del 25% del numeral 10 del art. 206 con su límite de 790 UVT.

**Cuidado con la confusión.** "No sujeta a retención por este procedimiento" y "exenta de renta" son cosas distintas. La primera es una regla de cálculo; la segunda, un beneficio tributario.

**Ejemplo.** Trabajador con salario y prima: la prima no entra en el cálculo mensual del procedimiento 1, pero sí en los pagos laborales del año para efectos de la declaración.""",
"ET-206", 2026, art="ET arts. 206 y 385")

add("¿Los gastos de representación de un juez están exentos?",
"""**Sí, el 25% de su salario.**

El numeral 7 del art. 206 del ET: en el caso de los **Magistrados de los Tribunales, sus Fiscales y Procuradores Judiciales**, se considera como gastos de representación exentos un porcentaje equivalente al **cincuenta por ciento (50%) de su salario**. Y para los **Jueces de la República** el porcentaje exento es del **veinticinco por ciento (25%)** sobre su salario.

**Ejemplo.** Juez con salario de $20.000.000 mensuales:

1. Porcentaje exento: 25%
2. Parte exenta: $20.000.000 × 25% = **$5.000.000**

**Y el numeral 9** tiene una regla análoga: los gastos de representación de **rectores y profesores de universidades públicas**, que **no podrán exceder del cincuenta por ciento (50%) de su salario**.

**Ojo:** son porcentajes sobre el **salario**, y aplican a los cargos que la norma nombra. No es una exención general del 25% para todo empleado público.

**Y recuerde:** estas rentas exentas compiten dentro del límite del 40%/1.340 UVT del art. 336.""",
"ET-206", 2026, art="ET arts. 206 y 336", computos=[pct(20000000, 25), 1340])

add("¿Quiénes no están obligados a declarar renta?",
f"""El art. 592 del ET enumera cinco grupos:

1. **Personas naturales y sucesiones ilíquidas que no sean responsables de IVA**, que en el año gravable hayan obtenido **ingresos brutos inferiores a 1.400 UVT** y cuyo **patrimonio bruto** al último día del año **no exceda de 4.500 UVT**.
2. **Personas naturales o jurídicas extranjeras sin residencia o domicilio** en el país, cuando **la totalidad de sus ingresos** haya estado sometida a la retención de los **arts. 407 a 411** y esa retención, así como la de remesas cuando fuere del caso, les haya sido practicada.
3. Los **asalariados** a quienes se les eliminó la declaración tributaria.
4. Los contribuyentes señalados en el **art. 414-1**.
5. Las personas naturales que pertenezcan al **monotributo**.

**Los topes en pesos de 2026** (UVT de $52.374):

1. Ingresos: 1.400 UVT = ${money(uvt(1400, 2026).raw)} → **${uvt(1400, 2026).s}**
2. Patrimonio: 4.500 UVT = ${money(uvt(4500, 2026).raw)} → **${uvt(4500, 2026).s}**

**Ojo con el numeral 1:** las tres condiciones son acumulativas (no responsable de IVA, ingresos bajo el tope, patrimonio bajo el tope).""",
"ET-592", 2026, computos=[uvt(1400, 2026), uvt(4500, 2026)])

add("Soy asalariado. ¿Con qué requisitos no declaro renta?",
f"""El art. 593 del ET fija los requisitos adicionales para los **asalariados**.

Sin perjuicio del numeral 1 del art. 592, no presentarán declaración los asalariados cuyos **ingresos brutos provengan por lo menos en un 80% de pagos originados en una relación laboral o legal y reglamentaria**, siempre que en el año gravable se cumplan:

1. que el **patrimonio bruto** al último día del año **no exceda de 4.500 UVT**;
2. que **no sean responsables del IVA**;
3. los demás requisitos que el numeral 3 del artículo establece.

**Cuánto es 4.500 UVT en 2026:** 4.500 × $52.374 = **${uvt(4500, 2026).s}**.

**Dos precisiones de los parágrafos:**
- **parágrafo 2:** dentro de los ingresos que sirven de base **no se incluyen** los de enajenación de activos fijos, ni los provenientes de loterías, rifas, apuestas o similares;
- **parágrafo 3:** dentro de los ingresos de la relación laboral **se entienden incorporadas las pensiones** de jubilación, vejez, invalidez y muerte.

**Y el parágrafo 1:** el asalariado debe **conservar los certificados de retención** y exhibirlos cuando la DIAN lo requiera.""",
"ET-593", 2026, computos=[uvt(4500, 2026)])

add("¿Qué otros requisitos hay para no estar obligado a declarar?",
f"""El art. 594-3 del ET agrega tres topes, además de los del art. 592:

a) que los **consumos mediante tarjeta de crédito** durante el año gravable **no excedan 1.400 UVT**;
b) que el **total de compras y consumos** durante el año **no supere 1.400 UVT**;
c) que el **valor total acumulado de consignaciones bancarias, depósitos o inversiones financieras** durante el año **no exceda 1.400 UVT**.

**En pesos de 2026**, con la UVT de $52.374: 1.400 × $52.374 = ${money(uvt(1400, 2026).raw)} → **${uvt(1400, 2026).s}** para cada uno de los tres topes.

**Cómo funciona.** No basta con estar bajo los topes de ingresos y patrimonio del art. 592: también hay que respetar estos tres, que miran el **consumo y el movimiento financiero**, no solo la renta.

**Ejemplo.** Persona con ingresos y patrimonio bajo los topes del 592, pero que compró $80.000.000 con tarjeta de crédito en 2026: supera el tope de $73.324.000 y queda obligada a declarar.

**Ojo:** los tres topes son independientes; basta superar uno.""",
"ET-594-3", 2026, computos=[uvt(1400, 2026), 80000000])

add("¿El certificado de ingresos y retenciones reemplaza mi declaración de renta?",
"""**Sí, para los asalariados no declarantes.**

El art. 594 del ET: para los **asalariados no declarantes**, el **certificado de ingresos y retenciones**, con el cumplimiento de los requisitos señalados en las normas legales, **reemplaza para todos los efectos la declaración** del impuesto sobre la renta y complementarios.

**"Para todos los efectos"** es una expresión fuerte: sirve como declaración ante la DIAN, para trámites y para acreditar la situación tributaria.

**Las condiciones:**
1. ser **asalariado no declarante** (es decir, cumplir los arts. 592 y 593);
2. que el certificado cumpla los **requisitos legales** de contenido (art. 379).

**Ejemplo.** Empleado con ingresos de $60.000.000, todos laborales, patrimonio de $100.000.000 y no responsable de IVA: con su certificado de ingresos y retenciones cumple, sin presentar declaración.

**Ojo:** si deja de cumplir los requisitos y queda obligado a declarar, el certificado ya no lo reemplaza.""",
"ET-594", 2026, art="ET arts. 379, 592, 593 y 594")

add("¿Qué pasa si estoy obligado a declarar y no declaro porque no me salía impuesto?",
"""**Es una infracción.** La obligación de declarar no depende de que resulte saldo a pagar.

El art. 592 del ET define **quién no está obligado**; si usted no encaja en ninguna de sus excepciones (ni en las del art. 593 ni en las del art. 594-3), **está obligado**, aunque el resultado sea saldo a favor o cero.

**Y el art. 594-2** del ET se ocupa de las **declaraciones tributarias presentadas por los no obligados**, lo que confirma que la categoría "no obligado" es una condición legal específica, no una consecuencia del resultado.

**Ejemplo.** Persona con ingresos de $90.000.000 (supera el tope de $73.324.000 de 2026) y retenciones que cubren todo el impuesto: **debe declarar** igual, porque su obligación nace de los topes, no del saldo.

**Consecuencia de no hacerlo.** Sanción por no declarar, que puede ser proporcional al impuesto o a los ingresos, según el caso.

**Ojo:** los topes se miden con la UVT del año gravable correspondiente.""",
"ET-592", 2026, art="ET arts. 592, 593 y 594-2")

add("¿Los dividendos que recibo de una sociedad nacional pagan impuesto?",
"""**Sí, pero con un régimen especial por subcédulas.**

El art. 342 del ET: los dividendos y participaciones **constituyen renta gravable** en cabeza de los socios personas naturales residentes, provengan de sociedades nacionales o extranjeras.

**El art. 343** los divide:
1. los distribuidos según el **numeral 3 del art. 49** (no constitutivos de renta para la sociedad) van a una subcédula gravada a la tarifa del **inciso 1 del art. 242**;
2. los provenientes de utilidades del **parágrafo 2 del art. 49** (ya gravadas) van a otra subcédula, con el tratamiento que el artículo indica.

**Y el art. 242** concreta las tarifas:
- los de la primera subcédula: tarifa del **art. 241**;
- los de la segunda: tarifa del **art. 240**, aplicada **una vez disminuido** el impuesto anterior.

**Además, hay retención:** el parágrafo del art. 242 fija una tabla con umbral de **1.090 UVT** y tarifa marginal del **15%** sobre el exceso.

**Ojo:** la cédula de dividendos **no admite costos ni deducciones** (art. 330).""",
["ET-342", "ET-242"], 2026, art="ET arts. 49, 242, 330, 342 y 343")

_rd = ret_dividendos(100000000)
add("¿Cómo funciona la retención sobre dividendos con el umbral de 1.090 UVT?",
f"""El parágrafo del art. 242 del ET fija la tabla de retención sobre el valor de los **dividendos brutos** pagados o decretados como exigibles en el período, **independientemente del número de cuotas** en que se fraccione.

**La tabla, en el texto consultado:**
- **desde 0 hasta 1.090 UVT:** tarifa marginal **0%**, retención **0%**;
- **más de 1.090 UVT en adelante:** tarifa marginal **15%**, y la retención se calcula como **(dividendos decretados exigibles en UVT − 1.090 UVT) × 15%**.

**Cuánto es 1.090 UVT en 2026.** {conv(1090)}

**Ejemplo exacto.** Dividendos de $100.000.000 en 2026:

1. UVT enteras del dividendo: $100.000.000 ÷ $52.374 = **{money(_rd[1])} UVT**. Se toma la parte entera, porque {money(_rd[1] + 1)} UVT ya superarían el dividendo ({money(_rd[1] + 1)} × $52.374 = ${money((_rd[1] + 1) * 52374)}).
2. Exceso sobre el umbral: {money(_rd[1])} − 1.090 = **{_rd[2]} UVT**
3. Ese exceso en pesos: {_rd[2]} × $52.374 = **${money(_rd[3])}**
4. Retención: ${money(_rd[3])} × 15% = **${money(_rd[0])}**

**Y el accionista imputa esa retención en su declaración de renta** (art. 373).

**Ojo con el orden del cálculo.** La tabla opera en UVT, no en pesos: primero se lleva el dividendo a UVT enteras, se resta el umbral y solo entonces se aplica el 15%. Calcular el 15% directamente sobre el exceso en pesos da otra cifra, porque el umbral en pesos ($57.088.000) está redondeado por el art. 868.

Para su caso concreto, consulte a un contador.""",
"ET-242", 2026,
computos=[_rd[0], _rd[1], _rd[2], _rd[3], (_rd[1] + 1) * 52374, 1090, uvt(1090, 2026), _rd[1] + 1])

add("¿La cédula de dividendos admite deducciones?",
"""**No.** El art. 330 del ET lo dice de forma expresa: **la cédula de dividendos y participaciones no admite costos ni deducciones**.

**Qué implica.** El dividendo entra completo como renta líquida cedular; no se le restan gastos, intereses ni comisiones asociadas a la inversión.

**Cómo se depura entonces.** Solo con lo que el art. 343 permite: separar las dos subcédulas y aplicar a cada una la tarifa que corresponde.

**Ejemplo.** Dividendo de $50.000.000: la renta líquida de esa cédula es $50.000.000 (sujeta a la subcédula que corresponda), sin restar nada.

**Por qué.** El dividendo ya fue depurado en cabeza de la sociedad: los costos y gastos se restaron allí. Permitir otra deducción sería un doble beneficio, justo lo que prohíbe el art. 330 al impedir el reconocimiento simultáneo en varias cédulas.

**Ojo:** sí existe la retención del parágrafo del art. 242, que se imputa contra el impuesto, pero eso no es una deducción de la base.""",
"ET-330", 2026, art="ET arts. 330, 342 y 343", computos=[50000000])

add("¿Puedo compensar la pérdida de un arriendo contra mi salario?",
"""**No.** Las pérdidas de una cédula **solo se compensan contra rentas de la misma cédula**.

El art. 330 del ET: las pérdidas incurridas dentro de una cédula **solo podrán ser compensadas contra las rentas de la misma cédula**, en los siguientes períodos gravables, teniendo en cuenta los límites y porcentajes de compensación establecidos en las normas vigentes.

**Ejemplo.** Pérdida de $20.000.000 en un arriendo (renta de capital) y salario de $100.000.000 (renta de trabajo):

1. La pérdida es de la cédula general, componente rentas de capital
2. El salario también está en la **cédula general**
3. Por tanto, **sí pueden encontrarse dentro de la misma cédula general**

**Cuidado con la lectura.** El artículo habla de **cédulas** (general, pensiones, dividendos), no de los componentes internos de la cédula general. Una pérdida de rentas de capital y una renta de trabajo están ambas en la cédula general.

**Lo que no se puede:** compensar una pérdida de la cédula general contra rentas de **pensiones** o de **dividendos**.

**Parágrafo transitorio:** las pérdidas declaradas antes de 2019 solo podían imputarse contra la cédula general.""",
"ET-330", 2026, computos=[20000000, 100000000])

add("¿Cómo se calcula la renta líquida de la cédula general, paso a paso?",
f"""El art. 336 del ET fija el orden. Con ingresos de $200.000.000, ingresos no constitutivos de $10.000.000 y deducciones/rentas exentas de $90.000.000:

**Paso 1.** Se suman los ingresos de todo concepto, **excepto dividendos y ganancias ocasionales**:
`$200.000.000`

**Paso 2.** Se restan los ingresos no constitutivos de renta imputables:
`$200.000.000 − $10.000.000 = $190.000.000`

**Paso 3.** Se restan las rentas exentas y deducciones especiales, con dos límites:
- 40% de $190.000.000 = $76.000.000
- tope absoluto: 1.340 UVT = ${uvt(1340, 2026).s}
- límite aplicable: **$76.000.000** (el menor)

Como las deducciones declaradas ($90.000.000) superan el límite, solo se restan $76.000.000:
`$190.000.000 − $76.000.000 = $114.000.000`

**Paso 4.** En rentas no laborales y de capital se restan además los costos y gastos procedentes (numeral 4). Si no los hay, la renta líquida de la cédula general es **$114.000.000**.

**Paso 5.** A esa renta se aplica la tabla del art. 241, sumada con las demás cédulas (art. 331).

**Extra:** por dependientes se pueden restar 72 UVT cada uno, hasta 4, **por encima** del límite del paso 3.""",
"ET-336", 2026, art="ET arts. 241, 331 y 336", computos=[pct(190000000, 40), uvt(1340, 2026), 114000000])
