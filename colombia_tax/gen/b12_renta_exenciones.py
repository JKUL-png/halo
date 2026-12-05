# -*- coding: utf-8 -*-
"""Lote 12: renta PN - exenciones del art. 206 (30 ejemplos)."""
from common import ex, uvt, pct, money, conv

EXAMPLES = []


def add(*a, **k):
    EXAMPLES.append(ex(*a, **k))


add("Me accidenté en el trabajo y la empresa me pagó una indemnización. ¿Paga renta?",
"""**Está exenta, pero solo hasta el mínimo legal.**

El numeral 1 del art. 206 del ET declara exentas las **indemnizaciones por accidente de trabajo o enfermedad**.

**El límite está en el parágrafo 1 del mismo artículo:** la exención de los numerales 1, 2, 3, 4 y 6 **opera únicamente sobre los valores que correspondan al mínimo legal** de las normas laborales; **el excedente no está exento** del impuesto de renta y complementarios.

**Cómo se aplica.**

1. Se identifica el **mínimo legal** de la indemnización según las normas laborales.
2. Esa parte queda **exenta**.
3. Todo lo que se pague **por encima** es **renta gravable**.

**Ejemplo.** Indemnización reconocida de $50.000.000, con un mínimo legal de $35.000.000:

1. Parte exenta: $35.000.000
2. Parte gravable: $15.000.000
3. Esa diferencia entra a la cédula general como renta de trabajo

**Ojo:** la misma regla aplica a la indemnización por maternidad (numeral 2) y a los gastos de entierro (numeral 3).""",
"ET-206", 2026, computos=[50000000, 35000000, 15000000])

add("¿Cuál es la diferencia entre los gastos de representación de un magistrado, un juez y un rector?",
"""Los tres están en el art. 206 del ET, pero con porcentajes distintos:

| Cargo | Numeral | Porcentaje exento |
|---|---|---|
| **Magistrados de Tribunales, sus Fiscales y Procuradores Judiciales** | 7 | **50%** del salario |
| **Jueces de la República** | 7 | **25%** del salario |
| **Rectores y profesores de universidades públicas** | 9 | hasta **50%** del salario |

**Diferencias que importan:**

1. **Magistrados y jueces están en el mismo numeral (7)**, con porcentajes distintos. No es una regla única para la rama judicial.
2. **El numeral 9 tiene un tope explícito:** los gastos de representación "**no podrán exceder** del cincuenta por ciento (50%) de su salario". En el numeral 7 el porcentaje es fijo.
3. **El numeral 9 cubre a rectores y profesores de universidades públicas**; no aplica a universidades privadas.

**Ejemplo.** Salario de $20.000.000:

- magistrado: exentos $10.000.000 (50%)
- juez: exentos $5.000.000 (25%)
- rector de universidad pública: exentos hasta $10.000.000

**Ojo:** ninguno de estos numerales está cubierto por el límite del parágrafo 1 (mínimo legal).""",
"ET-206", 2026, computos=[pct(20000000, 50), pct(20000000, 25), 20000000])

add("¿El límite del mínimo legal del parágrafo 1 del art. 206 aplica a todas las exenciones?",
"""**No: solo a cinco numerales.**

El parágrafo 1 del art. 206 del ET dice que la exención prevista en los numerales **1, 2, 3, 4 y 6** opera **únicamente sobre los valores que correspondan al mínimo legal** de las normas laborales, y que **el excedente no está exento**.

**Los que quedan cubiertos por el límite:**
1. indemnizaciones por accidente de trabajo o enfermedad;
2. indemnizaciones por protección a la maternidad;
3. gastos de entierro del trabajador;
4. auxilio de cesantía e intereses sobre cesantías;
6. seguro por muerte, compensaciones por muerte y prestaciones sociales de las Fuerzas Militares y Policía.

**Los que NO están cubiertos:**
- numeral **5**: pensiones (tiene su propio límite de 1.000 UVT);
- numeral **7**: gastos de representación de magistrados, fiscales y jueces;
- numeral **8**: exceso del salario básico de militares y policías;
- numeral **9**: gastos de representación de rectores y profesores de universidades públicas;
- numeral **10**: el 25% de los pagos laborales (limitado a 790 UVT).

**Por qué importa.** Si alguien aplica el límite del mínimo legal a la exención del numeral 10, está restringiendo un beneficio que la norma no restringe de esa forma.""",
"ET-206", 2026)

add("¿Qué pasó con el factor prestacional de la Ley 50 de 1990?",
"""Fue **sustituido** por la exención del numeral 10 del art. 206.

El parágrafo 2 del art. 206 del ET lo dice al final: "La exención del factor prestacional a que se refiere el **artículo 18 de la Ley 50 de 1990** queda **sustituida** por lo previsto en este numeral".

**Qué significa.** El tratamiento que antes daba la Ley 50 de 1990 al factor prestacional ya no se aplica por separado: hoy rige la exención del **25% de los pagos laborales, limitada a 790 UVT anuales**.

**Y el mismo parágrafo 2 pone tres prohibiciones** para esa exención del 25%:
1. no se otorga sobre las **cesantías**;
2. no se otorga sobre la **porción de ingresos excluida o exonerada** por otras disposiciones;
3. no se otorga sobre la **parte gravable de las pensiones**.

**Ejemplo.** Un trabajador no puede sumar la antigua exención del factor prestacional **y** el 25% del numeral 10: son la misma cosa, y la segunda sustituyó a la primera.

**Ojo:** esta sustitución es una de las razones por las que el 25% se calcula **al final**, después de restar lo demás.""",
"ET-206", 2026)

add("Mi ingreso promedio fue de 380 UVT. ¿Cuánto de la cesantía queda exento?",
"""El **90%**.

El numeral 4 del art. 206 del ET: cuando el salario mensual promedio **excede de 350 UVT**, la parte no gravada se determina con esta tabla:

| Salario mensual promedio | Parte no gravada |
|---|---|
| **Entre 350 y 410 UVT** | **90%** |
| Entre 410 y 470 UVT | 80% |
| Entre 470 y 530 UVT | 60% |
| Entre 530 y 590 UVT | 40% |
| Entre 590 y 650 UVT | 20% |
| De 650 UVT en adelante | 0% |

**380 UVT cae en el primer rango: 90%.**

**Ejemplo en pesos.** Si la cesantía acumulada es de $30.000.000:

1. Parte no gravada: 90% = **$27.000.000**
2. Parte gravada: 10% = **$3.000.000**

**Cuánto es el límite de 410 UVT en 2026:** """ + conv(410) + """

**Ojo:** apenas se cruza el umbral de 350 UVT, la exención total se pierde y se entra a un porcentaje. No hay zona de transición.""",
"ET-206", 2026, computos=[pct(30000000, 90), pct(30000000, 10), uvt(410, 2026), 380])

add("Gano 500 UVT mensuales en promedio. ¿Qué parte de mi cesantía es gravable?",
"""El **40%**.

**Ubicación en la tabla del numeral 4 del art. 206 del ET:** 500 UVT cae en el rango **entre 470 y 530 UVT**, donde la parte **no gravada es del 60%**. Por tanto, la **gravada es el 40%**.

**Cálculo del rango en pesos de 2026:**

- 470 UVT: """ + conv(470) + """
- 530 UVT: """ + conv(530) + """

**Ejemplo.** Cesantía de $40.000.000:

1. Parte no gravada: 60% = **$24.000.000**
2. Parte gravada: 40% = **$16.000.000**

**Fíjese en el salto.** Con 470 UVT la parte no gravada era 80%; con 471 UVT baja a 60%. Un peso más de salario promedio puede costar 20 puntos de exención.

**Ojo:** el promedio se mide en los **seis últimos meses de vinculación**, así que un aumento de salario al final de la relación puede mover el rango.""",
"ET-206", 2026, computos=[pct(40000000, 60), pct(40000000, 40),
                          uvt(470, 2026), uvt(530, 2026), 500, 471])

add("Con 620 UVT de promedio, ¿me queda algo exento de cesantía?",
"""Sí, pero poco: el **20%**.

**Ubicación en la tabla del numeral 4 del art. 206 del ET:** 620 UVT cae en el rango **entre 590 y 650 UVT**, donde la parte no gravada es del **20%**.

**Los límites del rango en pesos de 2026:**

- 590 UVT: """ + conv(590) + """
- 650 UVT: """ + conv(650) + """

**Ejemplo.** Cesantía de $50.000.000:

1. Parte no gravada: 20% = **$10.000.000**
2. Parte gravada: 80% = **$40.000.000**

**Y el siguiente escalón es el cero.** Desde **650 UVT** en adelante la parte no gravada es del **0%**: la cesantía deja de estar exenta por completo.

**Cuánto es 650 UVT en 2026:** """ + conv(650) + """

**Conclusión práctica.** Por encima de ese umbral, la cesantía es renta gravable en su totalidad, y conviene tenerlo en cuenta al proyectar el impuesto del año.""",
"ET-206", 2026, computos=[pct(50000000, 20), pct(50000000, 80),
                          uvt(590, 2026), uvt(650, 2026), 620])

add("¿Cómo se calcula la exención de una indemnización sustitutiva de pensión?",
"""Con una **fórmula de 1.000 UVT por cada mes** que corresponda.

El numeral 5 del art. 206 del ET: las **indemnizaciones sustitutivas de las pensiones** y las **devoluciones de saldos de ahorro pensional** tienen el mismo tratamiento de las pensiones. Y precisa: para ese efecto, **el valor exonerado del impuesto será el que resulte de multiplicar la suma equivalente a 1.000 UVT**, calculadas **al momento de recibir la indemnización**, **por el número de meses** a los cuales esta corresponda.

**La fórmula:** `exención = 1.000 UVT × número de meses`

**Ejemplo.** Indemnización sustitutiva correspondiente a 18 meses, recibida en 2026:

1. Valor de 1.000 UVT en 2026: """ + conv(1000) + """
2. Meses: 18
3. Exención: 18 × $52.374.000 = **$942.732.000**

**Fíjese en el detalle temporal:** las 1.000 UVT se calculan **al momento de recibir la indemnización**, no con la UVT del año en que se causó el derecho.

**Ojo:** la fórmula es multiplicativa, así que el monto exento puede ser muy alto en indemnizaciones de muchos meses.""",
"ET-206", 2026, computos=[uvt(1000, 2026), 18, 942732000])

add("Me devolvieron el saldo de mi ahorro pensional. ¿Paga impuesto?",
"""**Tiene el tratamiento de las pensiones**, con la fórmula del numeral 5 del art. 206.

El artículo incluye expresamente "las **devoluciones de saldos de ahorro pensional**" en el mismo tratamiento de las indemnizaciones sustitutivas: el valor exonerado es el que resulte de multiplicar **1.000 UVT** (calculadas al momento de recibir el pago) por el **número de meses** a los cuales corresponda.

**Ejemplo.** Devolución de saldo correspondiente a 24 meses, recibida en 2026:

1. 1.000 UVT de 2026: """ + conv(1000) + """
2. Meses: 24
3. Exención: 24 × $52.374.000 = **$1.256.976.000**

**Qué pasa si el saldo es menor que la exención.** Se exime el saldo completo: la fórmula fija un techo, no un monto obligatorio.

**Y si es mayor.** El exceso sobre ese cálculo es gravable.

**Ojo con el requisito del parágrafo 3.** Para acceder a la exención del numeral 5, el contribuyente debe **cumplir los requisitos para acceder a la pensión** según la Ley 100 de 1993. Sin eso, la exención no procede aunque el pago se denomine devolución de saldo.""",
"ET-206", 2026, computos=[uvt(1000, 2026), 24, 1256976000])

add("Recibo pensión de sobrevivientes. ¿Cuánto está exento?",
"""Hasta **1.000 UVT del pago mensual**.

El numeral 5 del art. 206 del ET incluye las **pensiones de sobrevivientes** entre las que están gravadas **solo en la parte del pago mensual que exceda de 1.000 UVT**.

**En pesos de 2026:** """ + conv(1000) + """

**Ejemplo.** Pensión de sobrevivientes de $60.000.000 mensuales:

1. Parte exenta: $52.374.000
2. Parte gravada: $60.000.000 − $52.374.000 = **$7.626.000** mensuales

**El requisito del parágrafo 3.** Para tener derecho a la exención del numeral 5, el contribuyente debe **cumplir los requisitos necesarios para acceder a la pensión** de acuerdo con la **Ley 100 de 1993**.

**Y el art. 337** ubica estas rentas en la **cédula de pensiones**, que se depura con los límites del art. 206.

**Ojo:** la exención es **mensual**, no anual. No se acumulan las 1.000 UVT de cada mes en un solo cálculo anual.""",
"ET-206", 2026, art="ET arts. 206 y 337", computos=[uvt(1000, 2026), 7626000])

add("¿La pensión de invalidez tiene el mismo tratamiento que la de vejez?",
"""**Sí.** El numeral 5 del art. 206 del ET las trata en la misma lista: **jubilación, invalidez, vejez, de sobrevivientes y sobre riesgos profesionales**.

Todas están gravadas **solo en la parte del pago mensual que exceda de 1.000 UVT**, a partir del 1 de enero de 1998.

**En pesos de 2026:** """ + conv(1000) + """

**Ejemplo con pensión de invalidez de $45.000.000:**

1. Como está por debajo de $52.374.000, **no hay parte gravada**
2. La pensión queda exenta en su totalidad

**Y con $70.000.000:**

1. Exento: $52.374.000
2. Gravable: $17.626.000

**Dos precisiones:**
- el art. 337 del ET ubica estas rentas en la **cédula de pensiones**;
- el parágrafo 3 exige **cumplir los requisitos de la Ley 100** para acceder a la exención.

**Ojo:** "sobre riesgos profesionales" es la denominación que usa el artículo; hoy corresponde a riesgos laborales, pero el texto legal conserva la anterior.""",
"ET-206", 2026, art="ET arts. 206 y 337", computos=[uvt(1000, 2026), 45000000, 70000000, 17626000])

add("Asalariado con $180.000.000 al año, sin ingresos no constitutivos ni deducciones. ¿Cuánto le queda exento por el 25%?",
"""**$41.375.000**, porque se topa con las 790 UVT.

**Cálculo del tope en 2026:** """ + conv(790) + """

**Aplicación al caso.**

1. Base para el 25%: $180.000.000 (no hay ingresos no constitutivos ni deducciones que restar)
2. 25% de $180.000.000 = $45.000.000
3. Tope: **$41.375.000**
4. Se toma el menor: **$41.375.000**

**Cuándo muerde el tope.** El 25% supera las 790 UVT cuando los pagos laborales superan:

$41.375.000 ÷ 25% = **$165.500.000**

Es decir: por encima de ese salario anual, la exención queda fija en $41.375.000.

**Y el orden del numeral 10 del art. 206 importa.** La exención se calcula **una vez se detraigan** los ingresos no constitutivos de renta, las deducciones y las demás rentas exentas distintas de esta. Por eso aquí, al no haber nada que restar, la base es el total.""",
"ET-206", 2026, computos=[uvt(790, 2026), pct(180000000, 25), 165500000])

add("Tengo salario y pensión al mismo tiempo. ¿Cómo tributan?",
f"""**Por separado: van a cédulas distintas.**

El art. 330 del ET separa la depuración en tres cédulas independientes, y una de ellas es la de **rentas de pensiones** (literal b). El art. 337 confirma que son ingresos de esa cédula las pensiones de jubilación, invalidez, vejez, sobrevivientes y riesgos laborales.

**El salario** entra a la **cédula general** (rentas de trabajo), con las reglas del art. 336.

**La pensión** entra a la **cédula de pensiones**, con la exención de **1.000 UVT del pago mensual** del numeral 5 del art. 206. En 2026 ese umbral equivale a **${uvt(1000, 2026).s}** mensuales.

**Ejemplo.** Salario de $120.000.000 al año y pensión de $30.000.000 mensuales:

1. **Cédula general:** el salario, con el límite del 40% y el tope de 1.340 UVT del art. 336, más la renta exenta del numeral 10
2. **Cédula de pensiones:** los $30.000.000 mensuales están por debajo de ${uvt(1000, 2026).s}, así que la pensión queda **exenta**
3. Las rentas líquidas cedulares se suman para la renta líquida gravable (art. 331)

**Si la pensión fuera de $60.000.000 mensuales**, la parte gravada en la cédula de pensiones sería $60.000.000 − ${uvt(1000, 2026).s} = **${money(60000000 - uvt(1000, 2026).pesos)}** al mes.

**Dos advertencias:**
- el art. 332 prohíbe restar beneficios en cédulas sin ingresos y aplicar una misma renta exenta en dos cédulas;
- el art. 206, parágrafo 2, prohíbe aplicar el 25% del numeral 10 sobre la **parte gravable de las pensiones**.

Para su caso concreto, consulte a un contador.""",
"ET-206", 2026, art="ET arts. 206, 330, 331, 332 y 337",
computos=[uvt(1000, 2026), 60000000, 7626000])

add("¿Los aportes obligatorios a salud y pensión reducen la base de renta?",
"""**Sí, en la depuración de la cédula general.**

El art. 336 del ET, numeral 3, permite restar de la cédula general las **rentas exentas y deducciones especiales** imputables a esa cédula, con dos límites: **40%** del resultado del numeral anterior y **1.340 UVT anuales**.

Los **aportes obligatorios a salud y pensiones** son una de esas deducciones, y por eso quedan sujetos a los mismos topes.

**Ejemplo.** Ingresos de $120.000.000, sin ingresos no constitutivos:

1. Aportes obligatorios a salud y pensión: $9.600.000
2. Otros conceptos deducibles: $5.000.000
3. Total deducciones: $14.600.000
4. Tope del 40%: $48.000.000
5. Tope en UVT: """ + conv(1340) + """
6. Límite aplicable: $48.000.000
7. Como $14.600.000 no lo supera, se resta completo
8. Renta líquida: $105.400.000

**Ojo:** en la **retención mensual** estos aportes también disminuyen la base, pero por la vía del art. 387 y con reglas propias. Son dos cálculos distintos.

**Y no olvide:** el art. 332 impide aplicar la misma deducción en dos cédulas.""",
"ET-336", 2026, art="ET arts. 336, 387 y 332",
computos=[9600000, 5000000, 14600000, pct(120000000, 40), uvt(1340, 2026), 105400000])

add("Si mis deducciones superan el 40%, ¿las pierdo?",
"""**Sí, en la parte que exceda.** No hay arrastre al año siguiente.

El art. 336 del ET, numeral 3: las rentas exentas y deducciones especiales **no podrán exceder** el 40% del resultado del numeral anterior, **ni 1.340 UVT anuales**.

**Ejemplo.** Ingresos de $100.000.000, deducciones de $60.000.000:

1. Tope del 40%: $40.000.000
2. Tope en UVT: """ + conv(1340) + """
3. Límite aplicable: **$40.000.000**
4. Deducciones declaradas: $60.000.000
5. Solo se restan $40.000.000
6. **Los $20.000.000 restantes se pierden**

**Qué sí se puede hacer.** La deducción por dependientes (72 UVT cada uno, hasta 4) es **adicional** al límite, según el mismo numeral 3. Es la única vía para superar el techo sin perder el beneficio.

**Ojo:** el artículo no prevé arrastre de deducciones no utilizadas. A diferencia de las pérdidas (que el art. 330 permite compensar en períodos siguientes dentro de la misma cédula), las deducciones excedidas no se recuperan.""",
"ET-336", 2026, computos=[pct(100000000, 40), uvt(1340, 2026), 60000000, 20000000])

add("Tengo ingresos de arriendo y de salario. ¿Puedo restar los gastos del arriendo?",
"""**Sí, y no compiten con el límite del 40%.**

El art. 336 del ET, numeral 4: en la depuración de las **rentas no laborales y las rentas de capital** se pueden restar los **costos y gastos** que cumplan los requisitos generales de procedencia y que sean **imputables a esas rentas específicas**.

El arriendo es **renta de capital** (art. 335, numeral 2).

**Ejemplo.** Salario de $100.000.000 y arriendos de $40.000.000 con gastos de $12.000.000:

1. Ingresos totales: $140.000.000
2. Costos y gastos del arriendo (numeral 4): −$12.000.000 → $128.000.000
3. Rentas exentas y deducciones especiales (numeral 3), con el tope del 40% sobre $128.000.000 = $51.200.000
4. Se aplican las que correspondan

**El punto clave:** los costos y gastos del numeral 4 **no entran** en el límite del 40%. Se restan antes, como depuración propia de la renta de capital.

**Ojo:** hay que poder demostrar que el gasto es imputable al arriendo y que cumple los requisitos generales. Y el art. 334 faculta a la DIAN para fiscalizar exactamente esto.""",
"ET-336", 2026, art="ET arts. 334, 335 y 336",
computos=[100000000, 40000000, 12000000, 128000000, pct(128000000, 40)])

add("Soy consultor independiente. ¿Me conviene restar gastos o usar el 25% exento?",
"""**Hay que calcular las dos opciones y escoger la mayor.** No se pueden sumar.

El art. 336 del ET, numeral 4, permite restar los costos y gastos asociados a **rentas de trabajo que no provengan de una relación laboral**, caso en el cual el contribuyente debe **optar** entre:
- restar los **costos y gastos** procedentes, **o**
- la **renta exenta del numeral 10 del art. 206** (el 25%, con tope de 790 UVT).

**Ejemplo.** Honorarios de $200.000.000, gastos comprobados de $60.000.000:

**Opción A — gastos:**
1. Base: $200.000.000 − $60.000.000 = $140.000.000

**Opción B — 25% exento:**
1. 25% de $200.000.000 = $50.000.000
2. Tope: """ + conv(790) + """
3. Exención aplicable: $41.375.000
4. Base: $200.000.000 − $41.375.000 = $158.625.000

**En este ejemplo conviene la opción A** ($140.000.000 de base frente a $158.625.000).

**El punto de equilibrio.** La opción A gana cuando los gastos superan la exención efectiva; con el tope de 790 UVT, eso ocurre a partir de $41.375.000 de gastos.

**Ojo:** el parágrafo 5 del art. 206 regula esta opción, y el art. 336 remite a él.""",
"ET-336", 2026, art="ET arts. 206 y 336",
computos=[200000000, 60000000, 140000000, pct(200000000, 25), uvt(790, 2026),
          41375000, 158625000])

add("¿Puedo aplicar el 25% exento y además restar gastos?",
"""**No: hay que elegir uno de los dos.**

El art. 336 del ET, numeral 4, es explícito: para las rentas de trabajo que no provienen de relación laboral, los contribuyentes **deberán optar** entre restar los **costos y gastos procedentes** **o** la **renta exenta del numeral 10 del art. 206**, conforme al parágrafo 5 de ese artículo.

La palabra "optar" excluye la acumulación.

**Ejemplo.** Honorarios de $150.000.000 con gastos de $30.000.000:

- **Opción A:** base $150.000.000 − $30.000.000 = $120.000.000
- **Opción B:** 25% = $37.500.000; base $150.000.000 − $37.500.000 = $112.500.000

Aquí conviene la **opción B**.

**Y una advertencia sobre el tope.** La opción B está limitada a **790 UVT** anuales (""" + conv(790) + """). Si los honorarios son altos, el 25% se topa y la opción A suele ganar.

**Ojo:** esto aplica solo a rentas de trabajo **sin** relación laboral. Un asalariado no tiene esta elección: no resta gastos, solo deducciones y rentas exentas.""",
"ET-336", 2026, art="ET arts. 206 y 336",
computos=[150000000, 30000000, 120000000, pct(150000000, 25), 112500000, uvt(790, 2026)])

add("¿Qué gastos puedo restar si tengo rentas no laborales?",
"""Los que cumplan los **requisitos generales de procedencia** y sean **imputables** a esas rentas.

El art. 336 del ET, numeral 4: en la depuración de las rentas no laborales y de capital se pueden restar los costos y gastos "que cumplan con los requisitos generales para su procedencia establecidos en las normas de este Estatuto y que sean **imputables a estas rentas específicas**".

**Qué significa en la práctica:**
1. el gasto debe tener **relación de causalidad** con la actividad que produce la renta;
2. debe ser **necesario y proporcionado**;
3. debe estar **soportado** documentalmente.

**Ejemplo.** Venta de un bien que no es inventario (renta no laboral) por $80.000.000, con un costo de adquisición de $50.000.000:

1. Ingreso: $80.000.000
2. Costo imputable: $50.000.000
3. Renta líquida: **$30.000.000**

**Y el control.** El art. 334 del ET faculta a la DIAN para adelantar **programas de fiscalización** sobre los costos y gastos, y el art. 336-1 exige soportes electrónicos.

**Ojo:** no todo gasto personal entra. "Imputable a estas rentas específicas" es un filtro, no una fórmula.""",
"ET-336", 2026, art="ET arts. 334, 336 y 336-1",
computos=[80000000, 50000000, 30000000])

add("¿Qué pasa si no tengo ingresos en una cédula pero sí deducciones?",
"""**No puede restarlas.** El art. 332 del ET: solo podrán restarse beneficios tributarios **en las cédulas en las que se tengan ingresos**.

**Y agrega:** no se podrá imputar en más de una cédula una misma renta exenta o deducción.

**Ejemplo.** Persona que solo tiene rentas de trabajo y quiere aplicar una renta exenta propia de pensiones:

1. La cédula de pensiones no tiene ingresos
2. La renta exenta de pensiones **no se puede restar allí**
3. Tampoco se puede trasladar a la cédula general
4. Resultado: **el beneficio se pierde**

**Por qué existe la regla.** Evita dos maniobras:
- generar un saldo a favor artificial en una cédula vacía;
- duplicar un mismo beneficio en dos cédulas.

**El art. 330 refuerza:** los conceptos susceptibles de restarse **no podrán ser objeto de reconocimiento simultáneo en distintas cédulas ni generarán doble beneficio**.

**Ojo:** es una regla de asignación. Primero se identifican los ingresos por cédula; después se ubican los beneficios donde corresponden.""",
"ET-332", 2026, art="ET arts. 330 y 332")

add("¿Cómo se compara la renta presuntiva con mis rentas?",
"""Se compara con la **renta de la cédula general**, no con el total.

El art. 333 del ET: para efectos de los **arts. 188 y siguientes**, la base de renta presuntiva del contribuyente **se comparará con la renta de la cédula general**.

**Qué implica.** Las rentas de **pensiones** y de **dividendos** no entran en esa comparación. Solo la cédula general (trabajo, capital y no laborales).

**Ejemplo.** Persona con:
- renta líquida de la cédula general: $50.000.000
- renta de pensiones: $30.000.000
- renta presuntiva calculada: $70.000.000

La comparación es **$70.000.000 contra $50.000.000** (la cédula general), no contra $80.000.000 (el total). La presuntiva supera la renta de la cédula general.

**Por qué importa.** Si se comparara contra el total, las pensiones "cubrirían" la presuntiva y su efecto se diluiría.

**Ojo:** el artículo es una norma de remisión; el cálculo de la renta presuntiva está en los arts. 188 y siguientes, que **no forman parte de la fuente consultada**.""",
"ET-333", 2026, art="ET arts. 188 y 333",
computos=[50000000, 30000000, 70000000])

add("¿La DIAN revisa mis costos y gastos de la declaración?",
"""**Sí, con un programa específico.**

El art. 334 del ET: para efectos del **control de los costos y gastos**, la DIAN adelantará **programas de fiscalización** para verificar el cumplimiento de los criterios establecidos en el Estatuto para su aceptación.

**Qué significa.** La deducción no se presume: hay que probar que el gasto cumple los requisitos.

**Los soportes que exige el sistema:**
- art. 336-1: **factura electrónica de venta**, **comprobante de nómina electrónica** o **documentos equivalentes electrónicos**;
- y la obligación de **informar** cuando se excedan los topes indicativos de costos y gastos.

**Ejemplo.** Declarar $80.000.000 de gastos de una actividad sin facturas electrónicas es exactamente el supuesto que este artículo habilita a revisar.

**Consecuencia de un rechazo.** El gasto se suma a la renta líquida y aumenta el impuesto, más las sanciones del caso.

**Ojo:** este artículo no crea una obligación nueva para el contribuyente; crea una **facultad de control** para la Administración.""",
"ET-334", 2026, art="ET arts. 334 y 336-1")

add("¿Qué se considera renta de capital?",
"""El art. 335 del ET, numeral 2, las define: las obtenidas por concepto de **intereses, rendimientos financieros, arrendamientos, regalías y explotación de la propiedad intelectual**.

**La lista es taxativa para esa categoría.** Lo que no encaja allí cae en otra:
- **rentas de trabajo** (numeral 1): las del art. 103 del ET;
- **rentas no laborales** (numeral 3): **todos** los ingresos que no se clasifiquen en otra cédula, salvo dividendos y ganancias ocasionales.

**Ejemplo de clasificación:**

| Ingreso | Categoría |
|---|---|
| Intereses de un CDT | Renta de capital |
| Arriendo de un local | Renta de capital |
| Regalías por una marca | Renta de capital |
| Honorarios de consultoría | Renta de trabajo |
| Venta de un activo fijo | Renta no laboral |

**Por qué importa.** La clasificación decide qué costos y gastos se pueden restar (art. 336, numeral 4) y qué rentas exentas aplican.

**Ojo:** las tres categorías están dentro de la **misma cédula general** (art. 330, literal a), así que una pérdida de capital sí puede encontrarse con una renta de trabajo dentro de esa cédula.""",
"ET-335", 2026, art="ET arts. 330, 335 y 336")

add("Vendo una máquina que usaba en mi negocio. ¿En qué cédula va?",
"""En la **cédula general**, como **renta no laboral**.

El art. 335 del ET, numeral 3: son ingresos de rentas no laborales **todos los que no se clasifiquen expresamente en ninguna otra cédula**, con excepción de los **dividendos** y las **ganancias ocasionales**.

La venta de una máquina usada en el negocio no es renta de trabajo (art. 103) ni encaja en la lista de renta de capital (intereses, rendimientos, arrendamientos, regalías, propiedad intelectual). Tampoco es dividendo ni, en principio, ganancia ocasional. Por descarte: **renta no laboral**.

**Ejemplo.** Máquina vendida en $40.000.000, adquirida en $28.000.000:

1. Ingreso: $40.000.000
2. Costo imputable (numeral 4 del art. 336): $28.000.000
3. Renta líquida: **$12.000.000**

**Ojo con la ganancia ocasional.** Si el bien cumple los requisitos de los arts. 300 y siguientes (por ejemplo, casa de habitación o ciertos activos con más de dos años), podría tener otro tratamiento. Esos artículos **no forman parte de la fuente consultada**, así que aquí solo se señala la posibilidad.

**Y recuerde:** el art. 398 del ET prevé retención del 1% en la enajenación de activos fijos de personas naturales.""",
"ET-335", 2026, art="ET arts. 335, 336 y 398",
computos=[40000000, 28000000, 12000000])

add("¿Cuál es la diferencia entre renta líquida cedular y renta líquida gravable?",
"""La cedular es **por cédula**; la gravable es la **suma** de todas.

**Renta líquida cedular.** El art. 330 del ET: la depuración de cada cédula se hace de manera independiente y **el resultado constituye la renta líquida cedular**.

**Renta líquida gravable.** El art. 331: se **suman las rentas líquidas cedulares** obtenidas en trabajo, capital, no laborales, pensiones y dividendos, y a esa renta líquida gravable se aplica la tarifa del art. 241.

**Ejemplo.**

| Cédula | Renta líquida cedular |
|---|---|
| General (trabajo, capital, no laboral) | $80.000.000 |
| Pensiones | $20.000.000 |
| Dividendos y participaciones | $10.000.000 |
| **Renta líquida gravable** | **$110.000.000** |

**Por qué la distinción importa.** Los límites como el 40%/1.340 UVT se aplican **dentro de la cédula general**, no sobre el total. Si se aplicaran al total, se estaría dando un beneficio mayor al previsto.

**Ojo:** el art. 331 aclara que lo anterior es **sin perjuicio de las rentas líquidas especiales**.""",
"ET-331", 2026, art="ET arts. 330 y 331",
computos=[80000000, 20000000, 10000000, 110000000])

add("¿Puedo compensar la pérdida de un año anterior?",
"""**Sí, pero solo dentro de la misma cédula y con los límites vigentes.**

El art. 330 del ET: las pérdidas incurridas dentro de una cédula **solo podrán ser compensadas contra las rentas de la misma cédula**, en los siguientes períodos gravables, **teniendo en cuenta los límites y porcentajes de compensación establecidos en las normas vigentes**.

**Ejemplo.** Pérdida de $30.000.000 en rentas de capital en 2025 y renta de capital de $50.000.000 en 2026:

1. La pérdida es de la cédula general
2. La renta también es de la cédula general
3. Se puede compensar: base $50.000.000 − $30.000.000 = **$20.000.000**

**Lo que no se puede.** Compensar esa pérdida contra rentas de **pensiones** o de **dividendos**: son cédulas distintas.

**El parágrafo transitorio.** Las pérdidas declaradas en períodos anteriores a **2019** únicamente podían imputarse contra la **cédula general**, con los límites y porcentajes vigentes.

**Ojo:** el artículo remite a "los límites y porcentajes" de otras normas que no están en la fuente. Aquí se explica el principio de la cédula, no el porcentaje de compensación.""",
"ET-330", 2026, computos=[30000000, 50000000, 20000000])

add("¿Los dividendos que recibo se suman con mi salario para calcular el impuesto?",
"""**Se suman solo al final, para la renta líquida gravable, pero cada uno se depuró aparte.**

El art. 330 del ET: la depuración se hace de manera independiente en tres cédulas, y una es **dividendos y participaciones**.

El art. 331: se **suman las rentas líquidas cedulares** para obtener la renta líquida gravable.

**Ejemplo.** Salario de $100.000.000 (cédula general) y dividendos de $40.000.000 (cédula de dividendos):

1. Cédula general: se depura con sus reglas (40%/1.340 UVT, etc.)
2. Cédula de dividendos: **no admite costos ni deducciones** (art. 330), así que entra completa
3. Se suman las rentas líquidas cedulares
4. A esa suma se aplica la tarifa del art. 241 (art. 331)

**Dos advertencias:**
- el art. 332 impide aplicar la misma renta exenta o deducción en dos cédulas;
- los dividendos se dividen en **dos subcédulas** (art. 343) con tarifas distintas, así que "sumarlos" no significa tratarlos igual.

**Ojo:** la cédula de dividendos no admite deducciones justamente porque la utilidad ya se depuró en cabeza de la sociedad.""",
"ET-330", 2026, art="ET arts. 330, 331, 332 y 343",
computos=[100000000, 40000000])

add("¿Qué pasa si un gasto lo quiero usar en dos cédulas?",
"""**No se puede.** El art. 330 del ET: los conceptos susceptibles de ser restados **no podrán ser objeto de reconocimiento simultáneo en distintas cédulas ni generarán doble beneficio**.

Y el art. 332 lo repite desde otro ángulo: **no se podrá imputar en más de una cédula una misma renta exenta o deducción**.

**Ejemplo.** Un gasto de $10.000.000 relacionado con un inmueble que genera arriendo (renta de capital) y que además se usa para una actividad no laboral:

1. Hay que **asignarlo** a una de las dos categorías, con criterio de imputación
2. No se puede restar $10.000.000 en cada una
3. Si se usa parcialmente en cada actividad, se **prorratea** y se imputa la parte correspondiente

**Por qué existe la regla.** Sin ella, un mismo gasto podría reducir dos veces la base, y el beneficio sería doble.

**Ojo:** el art. 490 del ET tiene una lógica parecida en IVA, con la imputación proporcional cuando el destino es mixto. Son reglas distintas para impuestos distintos, pero comparten el principio: **no duplicar**.""",
"ET-330", 2026, art="ET arts. 330, 332 y 490", computos=[10000000])

add("¿Cómo se determina la renta líquida de la cédula general si tengo pérdida?",
"""Se resta la pérdida dentro de la misma cédula, y si el resultado es negativo, queda como pérdida cedular.

El art. 330 del ET: la depuración es independiente por cédula y **las pérdidas incurridas dentro de una cédula solo podrán ser compensadas contra las rentas de la misma cédula**, en los siguientes períodos.

**Ejemplo.** Cédula general con:
- rentas de trabajo: $60.000.000
- renta de capital (arriendo): $10.000.000
- pérdida no laboral: −$25.000.000

1. Suma dentro de la cédula: $60.000.000 + $10.000.000 − $25.000.000 = **$45.000.000**
2. Si la pérdida hubiera sido de $80.000.000, el resultado sería **−$10.000.000**: una pérdida cedular que se compensa en períodos siguientes contra rentas de la misma cédula

**Ojo:** la pérdida **no** se compensa contra pensiones ni dividendos, porque son cédulas distintas.

**Y el parágrafo transitorio:** las pérdidas anteriores a 2019 solo se imputaban contra la cédula general.

**Advertencia:** el artículo remite a "límites y porcentajes" de compensación de otras normas que no están en la fuente.""",
"ET-330", 2026, computos=[60000000, 10000000, 25000000, 45000000, 80000000, 10000000])

add("¿Cuánto puedo deducir por un dependiente en la declaración y cuánto en la retención?",
"""Son **dos deducciones distintas**, con topes distintos:

| Momento | Regla | Tope |
|---|---|---|
| **Declaración anual** | art. 336, numeral 3 | **72 UVT por dependiente**, hasta 4 |
| **Retención mensual** | art. 387 | **10% de los ingresos brutos del mes**, máximo **32 UVT** |

**En pesos de 2026:**

- declaración: """ + conv(72) + """ por dependiente
- retención: """ + conv(32) + """ al mes como máximo

**Ejemplo con un dependiente y salario de $50.000.000 mensuales.**

**En la retención:**
1. 10% de $50.000.000 = $5.000.000
2. Tope: $1.676.000
3. Se toma el menor: **$1.676.000** mensuales

**En la declaración:**
1. 72 UVT = **$3.771.000** anuales
2. Y es **adicional** al límite del 40%/1.340 UVT

**Ojo:** no se acumulan. La deducción del art. 387 reduce la base de retención mes a mes; la del art. 336 reduce la renta líquida en la declaración. Cada una opera en su momento.

**Y quién es dependiente** lo define el parágrafo 2 del art. 387.""",
"ET-336", 2026, art="ET arts. 336 y 387",
computos=[uvt(72, 2026), uvt(32, 2026), pct(50000000, 10), 50000000])

add("¿Los pagos a medicina prepagada reducen mi renta?",
"""**Sí, como deducción de la base de retención, con un tope de 16 UVT mensuales.**

El art. 387 del ET permite disminuir de la base de retención los **pagos por salud**, siempre que el valor mensual **no supere dieciséis (16) UVT**.

**Qué pagos califican** (literales del artículo):
a) contratos de prestación de servicios con **empresas de medicina prepagada** vigiladas por la Superintendencia Nacional de Salud, que impliquen protección al trabajador, su cónyuge, sus hijos y/o dependientes;
b) **seguros de salud** expedidos por compañías vigiladas por la Superintendencia Financiera, con la misma limitación.

**Tope en 2026:** """ + conv(16) + """ mensuales.

**Ejemplo.** Pagos de medicina prepagada de $1.500.000 en el mes:

1. Tope: $837.984 → aproximado **$838.000**
2. Solo se disminuye **$838.000**
3. Los $662.000 restantes no reducen la base

**Ojo:** estos pagos deben cumplir las **condiciones de control** que señale el Gobierno Nacional. No basta con el comprobante de pago.

**Y en la declaración anual** no hay una deducción equivalente a esta: el art. 387 regula la base de **retención**.""",
"ET-387", 2026, computos=[uvt(16, 2026), 1500000, 662000])

add("¿Puedo pedir que me retengan más de lo que corresponde?",
"""**Sí.** El parágrafo 3 del art. 383 del ET lo permite: las personas naturales podrán **solicitar la aplicación de una tarifa de retención superior** a la determinada conforme a ese artículo, para lo cual deberán **indicarla por escrito** al respectivo pagador.

Y el incremento aplica **a partir del mes siguiente a la presentación de la solicitud**.

**Lo que no se puede:** pedir una tarifa **menor**. El artículo solo habilita el aumento.

**Ejemplo.** Trabajador cuya tarifa sería del 8% y que pide el 12%:

1. Presenta solicitud escrita en marzo
2. Desde abril, el pagador retiene al 12%
3. En la declaración de renta imputa todo lo retenido (art. 373)

**Por qué alguien lo hace.** Para evitar un saldo a pagar alto al declarar: retener más durante el año equivale a pagar a cuenta.

**Ojo:** la solicitud debe ser **escrita**. Una instrucción verbal no cumple el requisito, y el pagador no está obligado a aplicarla.

**Y el art. 373** garantiza que lo retenido de más se impute: se deduce del total del impuesto en la liquidación privada.""",
"ET-383", 2026, art="ET arts. 373 y 383")

add("¿La prima de navidad del sector público se calcula igual que la prima de servicios?",
"""**No para efectos de la retención.** El art. 385 del ET las trata distinto.

Ese artículo aplica el procedimiento 1 a los pagos gravables **diferentes de**:
- la **cesantía**;
- los **intereses sobre cesantía**;
- la **prima mínima legal de servicios del sector privado**;
- la **prima de navidad del sector público**.

**Qué significa.** Ni la prima de servicios del sector privado ni la prima de navidad del sector público entran en el cálculo mensual del procedimiento 1. Quedan por fuera de esa base.

**Pero cuidado con la conclusión.** Estar por fuera de ese procedimiento **no las vuelve exentas de renta**. En la declaración siguen siendo pagos laborales, y entran en la base del 25% del numeral 10 del art. 206, con su tope de 790 UVT.

**Ejemplo.** Empleado con salario de $5.000.000 y prima de servicios:

1. El cálculo mensual del procedimiento 1 usa el salario, sin la prima
2. En la declaración anual, la prima suma a los pagos laborales del año

**Ojo:** "no sujeta a este procedimiento" y "exenta" son cosas distintas.""",
"ET-385", 2026, art="ET arts. 206, 383 y 385", computos=[5000000])

add("¿Cómo se calcula la retención si el pago cubre menos de 30 días?",
"""Se **mensualiza** el pago y luego se aplica el porcentaje.

El art. 385 del ET, procedimiento 1: si los pagos se realizan por períodos inferiores a treinta (30) días, la retención podrá calcularse así:

a) el **valor total de los pagos gravables** del período se **divide por el número de días** a que correspondan y el resultado se **multiplica por 30**;
b) se determina el **porcentaje de retención** que figure en la tabla frente al valor obtenido, y **ese porcentaje se aplica a la totalidad de los pagos gravables** del período.

**Ejemplo.** Pago de $2.000.000 por 20 días de trabajo:

1. Valor diario: $2.000.000 ÷ 20 = $100.000
2. Mensualizado: $100.000 × 30 = **$3.000.000**
3. Se busca el porcentaje de la tabla para $3.000.000 → supongamos 5%
4. Retención: **5% sobre $2.000.000** (el pago real, no el mensualizado) = $100.000

**Fíjese en el detalle:** el porcentaje sale del valor mensualizado, pero se aplica al **pago efectivo**. Ese es el punto que más se equivoca.

**Ojo:** la tabla del art. 383 es una imagen en la fuente, así que aquí se explica el procedimiento, no los rangos.""",
"ET-385", 2026, art="ET arts. 383 y 385",
computos=[2000000, 20, 100000, 3000000, pct(2000000, 5)])

add("¿Cuándo se recalcula el porcentaje fijo de retención del procedimiento 2?",
"""En **junio y diciembre** de cada año.

El art. 386 del ET: los retenedores calcularán en los meses de **junio y diciembre** el porcentaje fijo de retención que deberá aplicarse a los ingresos de cada trabajador **durante los seis meses siguientes** a aquel en el cual se efectuó el cálculo.

**Cómo se obtiene el porcentaje:** es el que figure en la tabla frente al intervalo que corresponda a **dividir por 13 la sumatoria de todos los pagos gravables** de los **12 meses anteriores**, sin incluir cesantía ni sus intereses.

**Ejemplo.** Pagos gravables de los últimos 12 meses: $78.000.000.

1. Sumatoria: $78.000.000
2. Dividida por 13: **$6.000.000**
3. Ese valor se ubica en la tabla y de allí sale el porcentaje fijo
4. Ese porcentaje se aplica de julio a diciembre (si el cálculo fue en junio)

**Por qué se divide por 13.** Porque el cálculo incorpora la prima: se asume que el ingreso anual equivale a 13 pagos mensuales.

**Ojo:** el porcentaje es **fijo** durante el semestre. Si el salario cambia, el ajuste se hace en el siguiente cálculo.""",
"ET-386", 2026, art="ET arts. 383 y 386", computos=[78000000, 6000000])

add("¿Qué diferencia hay entre los dos procedimientos de retención sobre salarios?",
"""Uno **recalcula cada mes**; el otro **fija un porcentaje semestral**.

| | Procedimiento 1 (art. 385) | Procedimiento 2 (art. 386) |
|---|---|---|
| **Base** | los pagos del mes | porcentaje fijo calculado en junio y diciembre |
| **Frecuencia** | mes a mes | semestral |
| **Cálculo** | se ubica el pago en la tabla y se toma el valor a retener | se divide por 13 la suma de 12 meses y se busca el porcentaje |
| **Efecto** | se ajusta con cada variación del pago | da estabilidad al trabajador |

**Cuándo conviene cada uno.** El procedimiento 2 evita que un mes con pago alto genere una retención desproporcionada; el 1 refleja mejor la capacidad de pago real del mes.

**Ejemplo del procedimiento 2.** Pagos de 12 meses por $78.000.000:

1. $78.000.000 ÷ 13 = $6.000.000
2. Se busca el porcentaje para $6.000.000 en la tabla
3. Ese porcentaje se aplica a cada mes durante los seis meses siguientes

**Ojo:** la elección es del **retenedor**, no del trabajador ("el retenedor deberá aplicar el procedimiento establecido en este artículo, o en el artículo siguiente").

**Y la tabla del art. 383 es una imagen** en la fuente: aquí se explican los procedimientos, no los rangos.""",
"ET-385", 2026, art="ET arts. 383, 385 y 386", computos=[78000000, 6000000])

add("Me pagan alimentación en el trabajo. ¿Es ingreso para mí?",
"""**Depende de dos umbrales: 310 UVT de salario y 41 UVT mensuales de pago.**

El art. 387-1 del ET: los pagos del patrono a favor de **terceras personas** por alimentación del trabajador o su familia, o por suministro en restaurantes propios o de terceros, y los pagos por **vales o tiquetes** de alimentos, son:
- **deducibles** para el empleador;
- **no constituyen ingreso** para el trabajador, sino para el **tercero** que suministra los alimentos;

**siempre que el salario del trabajador beneficiado no exceda de 310 UVT**.

**Y el segundo umbral:** cuando los pagos en el mes **excedan 41 UVT**, el exceso **sí constituye ingreso tributario del trabajador**, sometido a retención por ingresos laborales.

**En pesos de 2026:**
- 310 UVT: """ + conv(310) + """
- 41 UVT: """ + conv(41) + """

**Ejemplo.** Salario de $10.000.000 (bajo 310 UVT) y alimentación de $2.500.000 en el mes:

1. Como el pago supera 41 UVT ($2.147.000), el exceso es ingreso: $2.500.000 − $2.147.000 = **$353.000**
2. Ese exceso entra como ingreso laboral del trabajador

**Excepción:** no aplica a los **gastos de representación** de las empresas, que son deducibles para estas.""",
"ET-387-1", 2026, computos=[uvt(310, 2026), uvt(41, 2026), 10000000, 2500000, 353000])

add("¿El tope del 40% de la base de retención se calcula sobre el pago bruto?",
"""**No: sobre el pago menos los ingresos no constitutivos.**

El art. 388 del ET: la suma total de deducciones y rentas exentas no podrá superar el **40% del resultado de restar del monto del pago o abono en cuenta los ingresos no constitutivos de renta** ni ganancia ocasional imputables.

**Ejemplo.** Pago de $30.000.000 con $6.000.000 de ingresos no constitutivos:

**Cálculo correcto:**
1. $30.000.000 − $6.000.000 = $24.000.000
2. Tope: 40% de $24.000.000 = **$9.600.000**

**Cálculo equivocado:**
1. 40% de $30.000.000 = $12.000.000
2. Da un tope **$2.400.000 más alto** del que permite la norma

**Por qué importa.** Con el cálculo equivocado se restan deducciones de más, la base baja y se retiene menos de lo debido. En una fiscalización, esa diferencia se cobra con intereses.

**Y la excepción del mismo artículo:** el límite **no aplica** a pensiones, indemnizaciones sustitutivas ni devoluciones de ahorro pensional.

**Ojo:** el art. 387 regula **qué** se resta; el art. 388, **hasta cuánto**. Son normas complementarias.""",
"ET-388", 2026, art="ET arts. 387 y 388",
computos=[30000000, 6000000, 24000000, pct(24000000, 40),
          pct(30000000, 40), 2400000])
add("¿Los aportes a pensión voluntaria reducen la retención?",
"""El art. 387 del ET los contempla entre las deducciones que se restan de la base de retención, junto con los intereses de vivienda, los pagos por salud y los dependientes.

**Lo que el artículo dice con precisión:** enumera las deducciones y fija topes explícitos para algunas:
- **pagos por salud**: máximo **16 UVT mensuales**;
- **dependientes**: **10%** de los ingresos brutos del mes, con tope de **32 UVT mensuales**;
- **intereses o corrección monetaria de vivienda**: la base se disminuye **proporcionalmente en la forma que indique el reglamento**.

**Para los aportes voluntarios**, el artículo remite a los límites que la ley señala para cada caso, sin fijar aquí un porcentaje propio.

**Ejemplo con los topes que sí están en el texto** (2026):

| Concepto | Tope mensual |
|---|---|
| Salud | """ + conv(16) + """ |
| Dependientes | """ + conv(32) + """ |

**Y el límite general:** todas estas deducciones, sumadas a las rentas exentas, **no pueden superar el 40%** del pago menos los ingresos no constitutivos (art. 388).

**Ojo:** las deducciones del art. 387 "se tendrán en cuenta en la declaración ordinaria del Impuesto sobre la Renta", como dice el propio artículo.""",
"ET-387", 2026, art="ET arts. 387 y 388", computos=[uvt(16, 2026), uvt(32, 2026)])
